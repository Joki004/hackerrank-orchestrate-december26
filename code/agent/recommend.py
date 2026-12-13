"""Rank each scope's passing ads for the client's objective and suggest how to fill the budget.

A recommendation for the model, not a decision: it sees numbers only, so the question, the
creative or another constraint can still give a reason to choose differently.
"""
from agent.booking import question_defines_options, recommend_single, single_booking_phrase
from agent.tools.calculate import (cost_per_outcome, meets_limit, net_value, project_outcomes,
                                   rate_pct)
from agent.value_terms import outcome_value

MIN_USD = 0.01


def recommend(pack):
    request = pack["request"]
    if question_defines_options(request):
        return {
            "objective": request["objective"], "fill_order": [], "no_candidate": [],
            "no_suggestion": "The question defines the booking options and their counts: compare them "
                             "and buy the one option with the most projected outcomes that passes the "
                             "limit. A bundle is one option even if it funds two markets.",
        }
    if single_booking_phrase(request):
        return recommend_single(pack)
    objective = request["objective"]
    budget = request["budget_usd"] or 0.0
    campaign_ads = [a["ad_id"] for a in pack["ads"] if a["ad_source"] == "campaign"]

    ranked, no_candidate = [], []
    for scope in pack["scopes"]:
        candidates, reason = _candidates(scope, campaign_ads, request)
        if candidates:
            ranked.append((scope, candidates))
        else:
            no_candidate.append({"scope_id": scope["scope_id"], "reason": reason})
    ranked.sort(key=lambda item: item[1][0]["sort"])  # best scope first

    allocations, remaining = _fill(ranked, budget)
    fill_order = [
        {
            "scope_id": scope["scope_id"],
            "region": scope["region"],
            "scope_cap_usd": scope["max_spend_usd"],
            "suggested_allocations": allocations[scope["scope_id"]],
            "ranking": [{k: v for k, v in c.items() if k != "sort"} for c in candidates],
        }
        for scope, candidates in ranked
    ]

    return {
        "objective": objective,
        "fill_order": fill_order,
        "no_candidate": no_candidate,
        "suggested_unallocated_usd": round(remaining, 2),
    }


def departures(plan, pack):
    """How the plan's allocations differ from the recommendation, one line per (ad, scope)."""
    if pack["recommendation"].get("no_suggestion"):
        return []
    suggested, planned = {}, {}
    for scope in pack["recommendation"]["fill_order"]:
        for item in scope["suggested_allocations"]:
            suggested[(item["ad_variant_id"], scope["scope_id"])] = item["allocation_usd"]
    for item in plan["allocations"]:
        pair = (item["ad_variant_id"], item["scope"]["scope_id"])
        planned[pair] = planned.get(pair, 0.0) + item["allocation_usd"]
    return [
        f"{ad_id} in {scope_id}: recommended USD {suggested.get((ad_id, scope_id), 0):g}, "
        f"your plan USD {planned.get((ad_id, scope_id), 0):g}"
        for ad_id, scope_id in sorted(set(suggested) | set(planned))
        if abs(suggested.get((ad_id, scope_id), 0) - planned.get((ad_id, scope_id), 0)) > MIN_USD
    ]


def _fill(ranked, budget):
    """Give money to the best (ad, scope) pairs first, across scopes, within caps and ad limits."""
    pairs = sorted(
        ((candidate, scope) for scope, candidates in ranked for candidate in candidates),
        key=lambda pair: pair[0]["sort"],
    )
    rooms = {scope["scope_id"]: scope["max_spend_usd"] for scope, _ in ranked}
    allocations = {scope_id: [] for scope_id in rooms}
    remaining = budget
    for candidate, scope in pairs:
        scope_id = scope["scope_id"]
        amounts = [remaining, rooms[scope_id], candidate["ad_limit"]]
        amount = round(min(x for x in amounts if x is not None), 2)
        if amount < MIN_USD:
            continue  # a second ad only gets money when a limit stops a better one
        allocations[scope_id].append({"ad_variant_id": candidate["ad_id"], "allocation_usd": amount})
        remaining = round(remaining - amount, 2)
        if rooms[scope_id] is not None:
            rooms[scope_id] = round(rooms[scope_id] - amount, 2)
    return allocations, remaining


def _candidates(scope, campaign_ads, request):
    """(candidates best first, None) or ([], why the scope has none)."""
    if not scope["eligible"]:
        return [], "scope is not eligible"
    cap = scope["max_spend_usd"]
    if cap is not None and cap <= 0:
        return [], "scope spend cap is 0"

    found, rejected = [], []
    for ad_id in campaign_ads:
        deliveries = [d for d in scope["deliveries"] if d["ad_id"] == ad_id]
        if not deliveries:
            continue
        candidate, why = _evaluate(scope, ad_id, deliveries, request)
        if candidate:
            found.append(candidate)
        else:
            rejected.append(f"{ad_id}: {why}")
    if found:
        return sorted(found, key=lambda c: c["sort"]), None
    return [], "; ".join(rejected) or "no campaign ad has delivery evidence here"


def _evaluate(scope, ad_id, deliveries, request):
    computed = [d["computed"] for d in deliveries]

    secondary = [c["secondary"] for c in computed if c["secondary"]["rate_percent"] is not None]
    if not secondary:
        return None, "no confirmed secondary result"
    rate = rate_pct(sum(s["numerator"] for s in secondary), sum(s["denominator"] for s in secondary))
    if not meets_limit(rate, request["secondary_operator"], request["secondary_limit_pct"]):
        return None, f"secondary {rate}% fails the limit"

    results = [c["cost_per_outcome"] for c in computed if c["cost_per_outcome"]["value_usd"] is not None]
    if not results:
        return None, "no confirmed outcome result"
    spend = sum(r["spend_usd"] for r in results)
    outcomes = sum(r["outcomes"] for r in results)
    cost = cost_per_outcome(spend, outcomes)

    limit = next((l["max_spend_usd"] for l in scope["ad_limits"]
                  if l["ad_id"] == ad_id and l["latest"]), None)
    ceiling = min(x for x in (scope["max_spend_usd"], limit, request["budget_usd"] or 0.0) if x is not None)
    if limit is not None and limit <= 0:
        return None, "ad limit is 0"

    candidate = {"ad_id": ad_id, "cost_per_outcome_usd": cost, "secondary_rate_percent": rate,
                 "ad_limit": limit}
    objective = request["objective"]
    if objective == "max_confirmed_outcomes":
        projected = project_outcomes(ceiling, spend, outcomes)
        candidate["projected_outcomes"] = projected
        candidate["sort"] = (-projected, cost)
    elif objective == "net_value":
        projected = project_outcomes(ceiling, spend, outcomes)
        value = net_value(projected, outcome_value(request, ad_id), request["incentive_cost_usd"], ceiling)
        if value is None:
            return None, "the request gives no outcome value"
        if value <= 0 < ceiling:
            return None, f"net value {value} USD is not positive"
        candidate["projected_net_value_usd"] = value
        # Value per dollar, so the best scope is filled first when the budget is short.
        candidate["sort"] = (-(value / ceiling) if ceiling else 0.0, cost)
    else:  # cost_per_outcome
        candidate["sort"] = (cost, -outcomes)
    return candidate, None
