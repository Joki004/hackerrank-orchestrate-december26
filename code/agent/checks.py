"""check_plan: the code gate every plan must pass (used by the agent and the evaluator).

Errors break a hard rule (the plan must be fixed).
Warnings are worth a second look but don't block the plan.
"""
import re

from agent.booking import single_booking_phrase
from agent.config import DEPARTURE
from agent.recommend import departures
from agent.tools.calculate import meets_limit, rate_pct

TOLERANCE = 0.01
RATE_TOLERANCE = 0.05  # percentage points; allows 95.7 for 95.65
# Source IDs that are valid citations but aren't rows of the starting pack.
EXTERNAL_PREFIXES = ("ab-test_", "arm_", "video-segment_", "media/", "campaign_", "case_")
ID_PATTERN = re.compile(r"^(?:[a-z_]+-[a-z]*_?\d+|(?:ad|arm|scope|delivery|case|campaign|ab-test)_\d+)$")


def check_plan(plan, pack):
    errors, warnings = [], []
    request = pack["request"]
    budget = request["budget_usd"] or 0.0
    scopes = {s["scope_id"]: s for s in pack["scopes"]}
    campaign_ads = {a["ad_id"] for a in pack["ads"] if a["ad_source"] == "campaign"}
    peer_ads = {a["ad_id"] for a in pack["ads"] if a["ad_source"] != "campaign"}

    allocations = plan.get("allocations") or []
    unallocated = plan.get("unallocated_budget_usd")

    # 1. Budget reconciles.
    total = 0.0
    for alloc in allocations:
        amount = alloc.get("allocation_usd")
        if not isinstance(amount, (int, float)) or amount <= 0:
            errors.append(f"Allocation must be a positive number: {alloc}")
            continue
        total += amount
    if not isinstance(unallocated, (int, float)) or unallocated < 0:
        errors.append(f"unallocated_budget_usd must be a number >= 0, got {unallocated!r}")
    elif abs(total + unallocated - budget) > TOLERANCE:
        errors.append(
            f"Budget does not reconcile: allocations {total:.2f} + unallocated "
            f"{unallocated:.2f} != budget {budget:.2f}"
        )

    # 2. Each allocation: eligible scope, campaign ad, caps, ad limits, secondary limit.
    per_scope = {}
    for alloc in allocations:
        ad_id = alloc.get("ad_variant_id")
        scope_id = (alloc.get("scope") or {}).get("scope_id")
        amount = alloc.get("allocation_usd")
        if not isinstance(amount, (int, float)):
            continue
        scope = scopes.get(scope_id)
        if scope is None:
            errors.append(f"{scope_id} is not a scope of this case")
            continue
        if not scope.get("eligible"):
            errors.append(f"{scope_id} is not eligible for funding")
        if ad_id in peer_ads:
            errors.append(f"{ad_id} is a peer ad and can't be funded")
        elif ad_id not in campaign_ads:
            errors.append(f"{ad_id} is not an ad of this campaign")
        per_scope[scope_id] = per_scope.get(scope_id, 0.0) + amount

        limit = _latest_ad_limit(scope, ad_id)
        if limit is not None and limit["max_spend_usd"] is not None:
            if amount > limit["max_spend_usd"] + TOLERANCE:
                errors.append(
                    f"{ad_id} in {scope_id}: {amount} exceeds ad limit "
                    f"{limit['max_spend_usd']} ({limit['limit_id']})"
                )

        _check_secondary(scope, ad_id, request, errors, warnings)

    for scope_id, spent in per_scope.items():
        cap = scopes[scope_id].get("max_spend_usd")
        if cap is not None and spent > cap + TOLERANCE:
            errors.append(f"{scope_id}: total {spent:.2f} exceeds scope cap {cap}")

    # 3. Reported secondary results of funded pairs must be the pack's figures.
    _check_reported(plan, allocations, scopes, request, errors)

    # 4. Constraints the model read in the question or booking text, where code can verify them.
    _check_constraints(plan, allocations, scopes, errors)
    _check_single_booking(plan, allocations, request, errors)
    _check_creative_targets(plan, campaign_ads, errors)

    # 5. Don't claim a departure from the recommendation that didn't happen.
    if (not errors and "recommendation" in pack and not pack["recommendation"].get("no_suggestion")
            and DEPARTURE.lower() in str(plan.get("rationale")).lower()
            and not departures(plan, pack)):
        errors.append(f"The amounts match the recommendation: remove the sentence starting '{DEPARTURE}'")

    # 6. Citations and rationale.
    known = known_ids(pack)
    for ref in plan.get("evidence_refs") or []:
        source_id = ref.get("source_id")
        if source_id not in known and not str(source_id).startswith(EXTERNAL_PREFIXES):
            warnings.append(f"Cited source {source_id!r} is not in the evidence pack")
    if not (plan.get("rationale") or "").strip():
        warnings.append("Rationale is empty")

    return {"ok": not errors, "errors": errors, "warnings": warnings}


def _latest_ad_limit(scope, ad_id):
    for limit in scope.get("ad_limits", []):
        if limit["ad_id"] == ad_id and limit.get("latest"):
            return limit
    return None


def _check_secondary(scope, ad_id, request, errors, warnings):
    """Funded ad must meet the secondary limit on its latest confirmed report in this scope."""
    operator, limit = request["secondary_operator"], request["secondary_limit_pct"]
    metric = request["secondary_metric"]
    rates, pending = [], False
    for delivery in scope.get("deliveries", []):
        if delivery["ad_id"] != ad_id:
            continue
        reports = [r for r in delivery.get("secondary_reports", []) if r.get("latest")]
        matching = [r for r in reports if r["metric"] == metric] or reports
        for report in matching:
            if report["status"] == "pending":
                pending = True
            else:
                rate = rate_pct(report["numerator"], report["denominator"])
                if rate is not None:
                    rates.append((rate, report["report_id"]))
    where = f"{ad_id} in {scope['scope_id']}"
    if rates:
        if not any(meets_limit(rate, operator, limit) for rate, _ in rates):
            shown = ", ".join(f"{rate}% ({rid})" for rate, rid in rates)
            errors.append(f"{where}: secondary {shown} fails {operator} {limit}")
    elif pending:
        warnings.append(f"{where}: secondary result is still pending at as_of")
    else:
        warnings.append(f"{where}: no secondary result available at as_of")


def _check_constraints(plan, allocations, scopes, errors):
    funded = [a for a in allocations if isinstance(a.get("allocation_usd"), (int, float))]
    for constraint in plan.get("constraints") or []:
        kind = constraint.get("type")
        if kind == "shared_cap":
            ads, cap = constraint.get("ads"), constraint.get("max_usd")
            if not isinstance(ads, list) or not isinstance(cap, (int, float)):
                errors.append(f"shared_cap needs a list 'ads' and a number 'max_usd': {constraint}")
                continue
            if len(set(map(str, ads))) < 2:
                continue  # one ad's limit applies per scope and is already checked above
            spent = sum(a["allocation_usd"] for a in funded if a.get("ad_variant_id") in ads)
            if spent > cap + TOLERANCE:
                errors.append(f"shared_cap: {', '.join(map(str, ads))} get {spent:g}, above {cap:g}")
        elif kind == "min_outcomes":
            minimum = constraint.get("value")
            if not isinstance(minimum, (int, float)):
                errors.append(f"min_outcomes needs a number 'value': {constraint}")
                continue
            for alloc in funded:
                ad_id = alloc.get("ad_variant_id")
                scope_id = (alloc.get("scope") or {}).get("scope_id")
                count = _outcomes(scopes.get(scope_id), ad_id)
                if count < minimum:
                    errors.append(f"min_outcomes: {ad_id} in {scope_id} has {count:g} confirmed "
                                  f"outcomes, fewer than {minimum:g}")


def _check_single_booking(plan, allocations, request, errors):
    """One allocation at most, if the model's constraints or the question's wording say so."""
    reasons = [c["type"] for c in plan.get("constraints") or []
               if c.get("type") in ("single_block", "full_budget_alternatives")]
    phrase = single_booking_phrase(request)
    reasons += [f'the question says "{phrase}"'] if phrase else []
    if reasons and len(allocations) > 1:
        errors.append(f"At most one allocation is allowed ({reasons[0]}), got {len(allocations)}: "
                      "fund one complete booking and leave the rest unallocated")


def _check_creative_targets(plan, campaign_ads, errors):
    for item in plan.get("creative_recommendations") or []:
        target = item.get("ad_variant_id")
        if target not in (None, "", "null") and target not in campaign_ads:
            errors.append(f"creative_recommendations targets {target}, which is not a campaign ad: use a "
                          "campaign ad, or null for a new idea, and cite a peer creative only as inspiration")


def _outcomes(scope, ad_id):
    """Confirmed qualifying outcomes of one ad in one scope."""
    return sum(
        d["computed"]["cost_per_outcome"]["outcomes"] or 0
        for d in (scope or {}).get("deliveries", [])
        if d["ad_id"] == ad_id
    )


def _check_reported(plan, allocations, scopes, request, errors):
    reported = {}
    for metric in plan.get("decision_metrics") or []:
        pair = (metric.get("ad_variant_id"), (metric.get("scope") or {}).get("scope_id"))
        reported.setdefault(pair, []).append(metric.get("secondary") or {})

    for ad_id, scope_id in dict.fromkeys(
        (a.get("ad_variant_id"), (a.get("scope") or {}).get("scope_id")) for a in allocations
    ):
        if scope_id not in scopes:
            continue  # already an error
        where = f"{ad_id} in {scope_id}"
        rates = _pack_rates(scopes[scope_id], ad_id)
        expected = " or ".join(
            f"value {rate}, meets_limit {str(meets_limit(rate, request['secondary_operator'], request['secondary_limit_pct'])).lower()}"
            for rate in rates
        ) or "value null, meets_limit null"
        entries = reported.get((ad_id, scope_id))
        if not entries:
            errors.append(f"{where}: add a decision_metrics entry with secondary {expected}")
            continue
        for entry in entries:
            if not _matches(entry.get("value"), entry.get("meets_limit"), rates, request):
                errors.append(
                    f"{where}: reported secondary value {entry.get('value')!r}, meets_limit "
                    f"{entry.get('meets_limit')!r} don't match the evidence: {expected}"
                )


def _pack_rates(scope, ad_id):
    """Confirmed secondary rates of one ad in one scope: per delivery, plus pooled."""
    results = [
        d["computed"]["secondary"]
        for d in scope.get("deliveries", [])
        if d["ad_id"] == ad_id and d["computed"]["secondary"]["rate_percent"] is not None
    ]
    rates = [r["rate_percent"] for r in results]
    if len(results) > 1:
        rates.append(rate_pct(sum(r["numerator"] for r in results), sum(r["denominator"] for r in results)))
    return list(dict.fromkeys(rates))


def _matches(value, verdict, rates, request):
    if not rates:
        return value is None and verdict is None
    if not isinstance(value, (int, float)):
        return False
    return any(
        abs(value - rate) <= RATE_TOLERANCE
        and verdict is meets_limit(rate, request["secondary_operator"], request["secondary_limit_pct"])
        for rate in rates
    )


def known_ids(pack):
    ids = {pack["request"]["case_id"], pack["request"]["campaign_id"]}
    ids.update(a["ad_id"] for a in pack["ads"])
    for scope in pack["scopes"]:
        ids.add(scope["scope_id"])
        ids.update(l["limit_id"] for l in scope.get("ad_limits", []))
        for delivery in scope.get("deliveries", []):
            ids.add(delivery["delivery_id"])
            ids.update(r["report_id"] for r in delivery.get("outcome_reports", []))
            ids.update(r["report_id"] for r in delivery.get("secondary_reports", []))
    for delivery in pack.get("peer_deliveries", []):
        ids.update((delivery["delivery_id"], delivery["scope_id"]))
        ids.update(r["report_id"] for r in delivery["outcome_reports"])
        ids.update(r["report_id"] for r in delivery["secondary_reports"])
    return ids


def collect_ids(value, found=None):
    """Every source ID or media path in a pack or a tool result."""
    found = set() if found is None else found
    if isinstance(value, dict):
        value = list(value.values())
    if isinstance(value, list):
        for item in value:
            collect_ids(item, found)
    elif isinstance(value, str) and (ID_PATTERN.match(value) or value.startswith("media/")):
        found.add(value)
    return found
