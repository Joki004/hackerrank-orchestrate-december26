"""Ranking when the question allows only one booking: suggest the single best option, or none."""
import re

from agent.tools.calculate import meets_limit, net_value, project_outcomes, rate_pct
from agent.value_terms import outcome_value

# Question wording that allows only one booking.
SINGLE_BOOKING_PHRASES = ("no partial blocks", "full-budget alternatives")
# Options defined in the question's own text (they can span markets): code can't rank them.
QUESTION_OPTIONS_PHRASE = "fixed booking options"
# Signed finance terms give each option's value in the ad limit's reason.
TERM_VALUE = re.compile(r"Contribution is \$([\d,]+(?:\.\d+)?) per qualifying")


def single_booking_phrase(request):
    question = str(request.get("question")).lower()
    return next((p for p in SINGLE_BOOKING_PHRASES if p in question), None)


def question_defines_options(request):
    return QUESTION_OPTIONS_PHRASE in str(request.get("question")).lower()


def recommend_single(pack):
    """The recommendation, with at most one suggested booking across all scopes."""
    request = pack["request"]
    objective = request["objective"]
    budget = request["budget_usd"] or 0.0
    campaign_ads = [a["ad_id"] for a in pack["ads"] if a["ad_source"] == "campaign"]

    options = [o for scope in pack["scopes"] for ad_id in campaign_ads
               if (o := _option(scope, ad_id, request, budget))]
    if objective == "net_value":
        viable = [o for o in options if (o.get("projected_net_value_usd") or 0) > 0]
        key = lambda o: (-o["projected_net_value_usd"], -o["projected_outcomes"])
    else:
        viable = [o for o in options if o["projected_outcomes"] > 0]
        key = lambda o: (-o["projected_outcomes"], o["price_usd"])
    best = min(viable, key=key, default=None)

    fill_order = []
    for scope in pack["scopes"]:
        ranking = sorted((o for o in options if o["scope_id"] == scope["scope_id"]),
                         key=lambda o: (o is not best, -o["projected_outcomes"]))
        if not ranking:
            continue
        chosen = best is not None and best["scope_id"] == scope["scope_id"]
        fill_order.append({
            "scope_id": scope["scope_id"],
            "region": scope["region"],
            "scope_cap_usd": scope["max_spend_usd"],
            "suggested_allocations": [{"ad_variant_id": best["ad_id"],
                                       "allocation_usd": best["price_usd"]}] if chosen else [],
            "ranking": ranking,
        })
    fill_order.sort(key=lambda s: not s["suggested_allocations"])
    return {
        "objective": objective,
        "single_booking": True,
        "fill_order": fill_order,
        "no_candidate": [],
        "suggested_unallocated_usd": round(budget - (best["price_usd"] if best else 0.0), 2),
    }


def _option(scope, ad_id, request, budget):
    """One complete booking of this ad in this scope, or None if it can't be bought or fails."""
    if not scope["eligible"]:
        return None
    computed = [d["computed"] for d in scope["deliveries"] if d["ad_id"] == ad_id]
    secondary = [c["secondary"] for c in computed if c["secondary"]["rate_percent"] is not None]
    results = [c["cost_per_outcome"] for c in computed if c["cost_per_outcome"]["value_usd"] is not None]
    if not secondary or not results:
        return None
    rate = rate_pct(sum(s["numerator"] for s in secondary), sum(s["denominator"] for s in secondary))
    if not meets_limit(rate, request["secondary_operator"], request["secondary_limit_pct"]):
        return None

    limit = next((l for l in scope["ad_limits"] if l["ad_id"] == ad_id and l["latest"]), None)
    cap = scope["max_spend_usd"]
    price = limit["max_spend_usd"] if limit and limit["max_spend_usd"] is not None else None
    if price is None:
        price = min(x for x in (budget, cap) if x is not None)
    if price <= 0 or price > budget or (cap is not None and price > cap):
        return None  # a booking is bought whole or not at all

    spend = sum(r["spend_usd"] for r in results)
    outcomes = sum(r["outcomes"] for r in results)
    projected = project_outcomes(price, spend, outcomes)
    option = {"ad_id": ad_id, "scope_id": scope["scope_id"], "price_usd": price,
              "projected_outcomes": projected, "secondary_rate_percent": rate}
    if request["objective"] == "net_value":
        term = TERM_VALUE.search(str((limit or {}).get("reason")))
        value = float(term.group(1).replace(",", "")) if term else outcome_value(request, ad_id)
        worth = net_value(projected, value, request.get("incentive_cost_usd"), price)
        if worth is None:
            return None
        option["projected_net_value_usd"] = worth
    return option
