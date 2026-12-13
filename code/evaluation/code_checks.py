"""Deterministic review of one scored case: output row, trace and rebuilt evidence pack."""
import json
import re

from agent.booking import question_defines_options
from agent.checks import TOLERANCE, check_plan, collect_ids, known_ids
from agent.evidence import build_pack
from agent.recommend import departures
from agent.departure import unbacked_reason
from agent.tools.ab_tests import get_ab_test
from agent.tools.calculate import meets_limit, rate_pct
from agent.tools.video import get_video_segments

ARRAY_FIELDS = {  # output column -> (plan key, fields the output guide asks for)
    "allocations_json": ("allocations", ("ad_variant_id", "scope", "allocation_usd")),
    "decision_metrics_json": ("decision_metrics", ("ad_variant_id", "scope", "primary", "secondary")),
    "creative_recommendations_json": ("creative_recommendations", ("element", "proposed_change")),
    "comparisons_json": ("comparisons", ("status", "arms", "varied", "held_fixed")),
    "evidence_refs_json": ("evidence_refs", ("source_id", "detail")),
}
STATUSES = {"confirmed", "pending", "unavailable", "partial_window", "projected"}


def check(case_id, row, trace):
    """{"errors", "notes", "plan", "pack", "tools", "checks"} for one case."""
    errors, notes = [], []
    pack = build_pack(case_id)
    calls = [c for r in trace["rounds"] for c in r["calls"]]
    result = {"errors": errors, "notes": notes, "pack": pack, "plan": None,
              "tools": _tool_counts(calls), "checks": []}
    plan = _parse_row(row, errors, notes)
    if plan is None:
        return result
    plan["constraints"] = trace["final_plan"].get("constraints") or []
    result["plan"] = plan
    _check_matches_trace(plan, trace["final_plan"], errors)

    gate = check_plan(plan, pack)
    errors.extend(gate["errors"])
    notes.extend(w for w in gate["warnings"] if "not in the evidence pack" not in w)
    _check_extra_constraints(plan, pack, errors)
    _check_blocks(plan, pack, errors)
    _check_choice(plan, pack, errors, notes)
    tool_ids = _tool_ids(calls, pack)
    read = {c["args"].get("comparison_id") for c in calls if c["tool"] == "get_ab_test"}
    _check_citations(plan, pack, tool_ids, read & set(pack["ab_tests_available"]), errors, notes)
    _check_metrics(plan, pack, _calculated(calls), errors, notes)

    if trace["fallback"]:
        notes.append(f"Fallback plan ({trace.get('fallback_kind') or 'empty'}): no agent plan was accepted.")
    differs = departures(plan, pack)
    unbacked = unbacked_reason(plan) if differs else None
    if unbacked:  # counts toward FAIL
        errors.append(f"Departs from the ranking without a listed constraint ({unbacked}): " + "; ".join(differs))
    _check_tool_use(plan, pack, calls, notes)

    result["checks"] = [
        f"rule check: {'passed' if gate['ok'] else 'failed'}",
        f"departs from ranking: {'yes' if differs else 'no'}",
        f"constraints: {', '.join(str(c.get('type')) for c in plan['constraints']) or 'none listed'}",
    ]
    return result


def _parse_row(row, errors, notes):
    if row is None:
        errors.append("No row in output.csv.")
        return None
    plan = {}
    for column, (key, fields) in ARRAY_FIELDS.items():
        try:
            items = json.loads(row[column])
            if not isinstance(items, list) or not all(isinstance(i, dict) for i in items):
                raise ValueError("not an array of objects")
        except (KeyError, TypeError, ValueError) as error:
            errors.append(f"{column} breaks the output contract: {error}")
            return None
        missing = sorted({f for item in items for f in fields if f not in item})
        if missing:
            notes.append(f"{column}: missing {', '.join(missing)}")
        plan[key] = items
    try:
        plan["unallocated_budget_usd"] = float(row["unallocated_budget_usd"])
    except (KeyError, TypeError, ValueError):
        errors.append("unallocated_budget_usd is not a number")
        return None
    plan["rationale"] = row.get("rationale") or ""
    for alloc in plan["allocations"]:
        if not isinstance(alloc.get("scope"), dict) or not isinstance(alloc.get("allocation_usd"), (int, float)):
            errors.append(f"Malformed allocation: {alloc}")
            return None
    for metric in plan["decision_metrics"]:
        for name in ("primary", "secondary"):
            status = (metric.get(name) or {}).get("status")
            if status not in STATUSES:
                notes.append(f"decision_metrics {name} status {status!r} is not in the output guide")
    for comparison in plan["comparisons"]:
        for name in ("arms", "varied", "held_fixed"):
            value = comparison.get(name, [])
            if not isinstance(value, list) or not all(isinstance(v, str) for v in value):
                notes.append(f"comparisons {name} is not a list of strings")
    return plan


def _check_matches_trace(plan, traced, errors):
    keys = ("allocations", "decision_metrics", "creative_recommendations", "comparisons", "evidence_refs")
    changed = [k for k in keys if plan[k] != traced.get(k)]
    if abs(plan["unallocated_budget_usd"] - float(traced["unallocated_budget_usd"])) > TOLERANCE:
        changed.append("unallocated_budget_usd")
    if changed:
        errors.append(f"output.csv differs from the traced plan in: {', '.join(changed)}")


def _check_extra_constraints(plan, pack, errors):
    """Constraint types code can verify beyond those check_plan already covers."""
    approved = [c.get("ad_id") for c in plan["constraints"] if c.get("type") == "approved_creative"]
    wrong = [a["ad_variant_id"] for a in plan["allocations"] if approved and a["ad_variant_id"] not in approved]
    if wrong:
        errors.append(f"approved_creative {', '.join(map(str, approved))}: also funds {', '.join(wrong)}")

    for constraint in plan["constraints"]:
        if constraint.get("type") == "audit_floor" and constraint.get("metric") == pack["request"]["secondary_metric"]:
            value, operator = constraint.get("value"), constraint.get("operator")
            if operator not in ("<=", ">=") or not isinstance(value, (int, float)):
                continue
            for alloc in plan["allocations"]:
                rates = _rates(pack, alloc["ad_variant_id"], alloc["scope"].get("scope_id"))
                if rates and not any(meets_limit(rate, operator, value) for rate in rates):
                    errors.append(f"audit_floor {operator} {value}: {alloc['ad_variant_id']} has {rates[0]}")


def _check_choice(plan, pack, errors, notes):
    """Where one booking is allowed, the funded one must be the best projection (or none)."""
    if question_defines_options(pack["request"]):
        notes.append("The booking options are defined in the question text: code cannot verify the choice.")
    if not pack["recommendation"].get("single_booking"):
        return
    best = [(item["ad_variant_id"], scope["scope_id"])
            for scope in pack["recommendation"]["fill_order"] for item in scope["suggested_allocations"]]
    funded = [(a["ad_variant_id"], a["scope"].get("scope_id")) for a in plan["allocations"]]
    if sorted(funded) != sorted(best):
        show = lambda pairs: ", ".join(f"{ad} in {scope}" for ad, scope in pairs) or "nothing"
        errors.append(f"Chosen booking is not the best projection: funds {show(funded)}, best is {show(best)}")


def _check_blocks(plan, pack, errors):
    """Signed indivisible bookings (from the ad limit's own terms) are funded in full or not at all."""
    blocks = {
        (limit["ad_id"], scope["scope_id"]): limit["max_spend_usd"]
        for scope in pack["scopes"] for limit in scope["ad_limits"]
        if limit["latest"] and "no partial placement" in (limit.get("reason") or "").lower()
    }
    for alloc in plan["allocations"]:
        pair = (alloc["ad_variant_id"], alloc["scope"].get("scope_id"))
        amount = alloc["allocation_usd"]
        if pair in blocks and amount > TOLERANCE and abs(amount - blocks[pair]) > TOLERANCE:
            errors.append(f"Partial block: {pair[0]} is funded ${amount:g} of its indivisible ${blocks[pair]:g} booking")


def _deliveries(pack, ad_id, scope_id):
    found = [d for s in pack["scopes"] if s["scope_id"] == scope_id
             for d in s["deliveries"] if d["ad_id"] == ad_id]
    return found or [d for d in pack["peer_deliveries"]
                     if d["ad_id"] == ad_id and d["scope_id"] == scope_id]


def _rates(pack, ad_id, scope_id):
    """Confirmed secondary rates per delivery, then pooled."""
    results = [d["computed"]["secondary"] for d in _deliveries(pack, ad_id, scope_id)]
    results = [r for r in results if r["rate_percent"] is not None]
    rates = [r["rate_percent"] for r in results]
    if len(results) > 1:
        rates.append(rate_pct(sum(r["numerator"] for r in results), sum(r["denominator"] for r in results)))
    return rates


def _tool_counts(calls):
    counts = {}
    for call in calls:
        counts[call["tool"]] = counts.get(call["tool"], 0) + 1
    return counts


def _tool_ids(calls, pack):
    """IDs the tools returned. Re-run them: stored results are cut at 2,000 characters."""
    found, as_of = set(), pack["request"]["as_of"]
    ads = {a["ad_id"]: a for a in pack["ads"]}

    for call in calls:
        args = call["args"]
        if call["tool"] == "get_ab_test" and args.get("comparison_id") in pack["ab_tests_available"]:
            collect_ids(get_ab_test(args["comparison_id"], as_of), found)
        elif call["tool"] == "get_video_segments" and args.get("delivery_id") in pack["video_segments_available"]:
            collect_ids(get_video_segments(args["delivery_id"], as_of), found)
        elif call["tool"] == "describe_media" and args.get("ad_id") in ads:
            found.add(ads[args["ad_id"]]["media_path"])
    return found


def _check_citations(plan, pack, tool_ids, read_tests, errors, notes):
    known = known_ids(pack) | tool_ids | set(pack["ab_tests_available"])
    media = {a["media_path"] for a in pack["ads"] if a["media_path"]}
    for ref in plan["evidence_refs"]:
        source = str(ref.get("source_id"))
        if source in known:
            continue
        if source == "campaign_brief":
            notes.append("Cites the campaign brief by name rather than by campaign ID")
        elif source in media:
            notes.append(f"Cites {source} without having opened it with describe_media")
        else:
            errors.append(f"Cites {source!r}, which is neither in the evidence pack nor returned by a tool")
    for comparison in plan["comparisons"]:
        cid = comparison.get("comparison_id")
        if comparison.get("status") == "analyzed" and cid not in read_tests:
            errors.append(f"Analyzed comparison {cid!r} was not returned by get_ab_test in this case")


def _calculated(calls):
    """Numbers the calculate tool returned in this case."""
    values = []
    for call in calls:
        if call["tool"] == "calculate":
            try:
                values.append(json.loads(call["result"]).get("result"))
            except ValueError:
                pass  # a cut-off result is never a single number
    return [v for v in values if isinstance(v, (int, float)) and not isinstance(v, bool)]


def _check_metrics(plan, pack, calculated, errors, notes):
    request = pack["request"]
    projected = {
        (item["ad_id"], scope["scope_id"]): [item.get("projected_outcomes"), item.get("projected_net_value_usd")]
        for scope in pack["recommendation"]["fill_order"] for item in scope["ranking"]
    }
    for metric in plan["decision_metrics"]:
        pair = (metric.get("ad_variant_id"), (metric.get("scope") or {}).get("scope_id"))
        deliveries = _deliveries(pack, *pair)
        if not deliveries:
            notes.append(f"Metric for {pair[0]} in {pair[1]}: no delivery of that ad there")
            continue
        where = f"{pair[0]} in {pair[1]}"
        secondary = metric.get("secondary") or {}
        value, rates = secondary.get("value"), _rates(pack, *pair)
        if isinstance(value, (int, float)):
            match = [r for r in rates if abs(r - value) <= 0.05]
            if not match:
                errors.append(f"{where}: reported secondary {value} does not match the pack {rates or 'no confirmed value'}")
            elif secondary.get("meets_limit") is not meets_limit(
                    match[0], request["secondary_operator"], request["secondary_limit_pct"]):
                errors.append(f"{where}: meets_limit {secondary.get('meets_limit')} is wrong for {match[0]}")
        primary = (metric.get("primary") or {}).get("value")
        if isinstance(primary, (int, float)):
            results = [d["computed"]["cost_per_outcome"] for d in deliveries]
            done = [r for r in results if r["value_usd"] is not None]
            figures = [r["value_usd"] for r in done] + [r["outcomes"] for r in done] + projected.get(pair, []) + calculated
            if len(done) > 1:
                spend, count = sum(r["spend_usd"] for r in done), sum(r["outcomes"] for r in done)
                figures += [round(spend / count, 2), count]
            if not any(f is not None and abs(f - primary) <= TOLERANCE for f in figures):
                notes.append(f"{where}: primary value {primary} is not a figure in the pack or a calculate result")


def _check_tool_use(plan, pack, calls, notes):
    question = pack["request"]["question"].lower()
    used = {c["tool"] for c in calls}
    if re.search(r"video|timestamp|(?<!soundgear )\bclips?\b|footage|opening shot", question) and not used & {
            "describe_media", "get_video_segments"}:
        notes.append("The question is about a video or timestamp, but no media or segment tool was called.")
    if pack["ab_tests_available"] and re.search(r"a/b|completed (test|trial|comparison)|experiment|arms?\b", question) \
            and "get_ab_test" not in used:
        notes.append("A completed test is available and the question asks about it, but get_ab_test was not called.")
    priced = re.search(r"\$[\d.]+ (of )?(media )?per arm|per arm|test fee", question)
    for comparison in plan["comparisons"]:
        if priced and comparison.get("status") == "proposed" and "estimated_cost_usd" not in comparison:
            notes.append("The question prices the test, but the proposed comparison has no cost and fit fields.")
