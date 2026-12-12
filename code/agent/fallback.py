"""The plan to use when no submission was accepted by the last round."""
from agent.checks import check_plan
from agent.config import MAX_ROUNDS
from agent.tools.calculate import meets_limit, project_outcomes, rate_pct

KINDS = {
    "last_clean_submission": "the last submitted plan with no rule-check errors",
    "ranking": "the code ranking's recommended plan",
    "empty": "nothing is funded until a plan can be verified",
}


def choose_fallback(pack, last_clean, constraints):
    """(plan, kind): a clean submission, else the ranking's plan if it passes, else an empty plan.

    `constraints` are those of the model's last submission; the ranking's plan must satisfy them.
    """
    why = f"No plan was accepted within {MAX_ROUNDS} rounds"
    for kind, plan in (("last_clean_submission", last_clean), ("ranking", _ranking_plan(pack, constraints))):
        if plan is not None and check_plan(plan, pack)["ok"]:
            note = f"Fallback: {why}, so this is {KINDS[kind]}."
            return dict(plan, rationale=f"{note} {plan['rationale']}".strip()), kind
    return fallback_plan(pack["request"], check_plan(last_clean, pack) if last_clean else None), "empty"


def fallback_plan(request, last_check=None, reason=None):
    """Spend nothing."""
    budget = request.get("budget_usd") or 0.0
    if reason is None:
        reason = f"No plan passed the rule check within {MAX_ROUNDS} rounds."
        if last_check and last_check["errors"]:
            reason += " Last errors: " + "; ".join(last_check["errors"])
    return {
        "constraints": [],
        "allocations": [],
        "unallocated_budget_usd": budget,
        "decision_metrics": [],
        "creative_recommendations": [],
        "comparisons": [],
        "evidence_refs": [{"source_id": request["case_id"], "detail": "Request budget and limits"}],
        "rationale": f"{reason} The full budget is left unallocated until a plan can be verified.",
    }


def _ranking_plan(pack, constraints):
    """The recommendation's suggested amounts as a full plan, or None if it suggests nothing."""
    request = pack["request"]
    allocations, metrics, refs = [], [], []
    for scope in pack["recommendation"]["fill_order"]:
        for item in scope["suggested_allocations"]:
            ad_id, amount = item["ad_variant_id"], item["allocation_usd"]
            pair = {"ad_variant_id": ad_id, "scope": {"scope_id": scope["scope_id"]}}
            primary, secondary, cited = _metrics(pack, ad_id, scope["scope_id"], amount)
            allocations.append(dict(pair, allocation_usd=amount))
            metrics.append(dict(pair, primary=primary, secondary=secondary))
            refs += [{"source_id": i, "detail": f"Basis for {ad_id} in {scope['scope_id']}"} for i in cited]
    if not allocations:
        return None
    spent = sum(a["allocation_usd"] for a in allocations)
    return {
        "constraints": constraints,
        "allocations": allocations,
        "unallocated_budget_usd": round((request["budget_usd"] or 0.0) - spent, 2),
        "decision_metrics": metrics,
        "creative_recommendations": [],
        "comparisons": [],
        "evidence_refs": refs,
        "rationale": "Amounts follow the ranking of ads that pass the secondary limit for the objective "
                     f"'{request['objective']}'. Creative conditions in the question were not reviewed.",
    }


def _metrics(pack, ad_id, scope_id, amount):
    """(primary, secondary, cited IDs) for one funded pair, from the pack's confirmed reports."""
    request = pack["request"]
    scope = next(s for s in pack["scopes"] if s["scope_id"] == scope_id)
    computed = [d["computed"] for d in scope["deliveries"] if d["ad_id"] == ad_id]
    results = [c["cost_per_outcome"] for c in computed if c["cost_per_outcome"]["value_usd"] is not None]
    checks = [c["secondary"] for c in computed if c["secondary"]["rate_percent"] is not None]
    spend, count = sum(r["spend_usd"] for r in results), sum(r["outcomes"] for r in results)
    rate = rate_pct(sum(s["numerator"] for s in checks), sum(s["denominator"] for s in checks))

    objective = request["objective"]
    ranked = next((item for s in pack["recommendation"]["fill_order"] if s["scope_id"] == scope_id
                   for item in s["ranking"] if item["ad_id"] == ad_id), {})
    if objective == "net_value":
        value, unit, status = ranked.get("projected_net_value_usd"), "USD", "projected"
    elif objective == "max_confirmed_outcomes":
        value, unit, status = project_outcomes(amount, spend, count), "outcomes", "projected"
    else:
        value, unit, status = round(spend / count, 2), "USD", "confirmed"
    primary = {"name": objective, "value": value, "unit": unit, "status": status}
    secondary = {
        "name": request["secondary_metric"], "value": rate, "unit": "percent", "status": "confirmed",
        "operator": request["secondary_operator"], "limit": request["secondary_limit_pct"],
        "meets_limit": meets_limit(rate, request["secondary_operator"], request["secondary_limit_pct"]),
    }
    cited = [r["outcome_report_id"] for r in results] + [s["secondary_report_id"] for s in checks]
    cited += [l["limit_id"] for l in scope["ad_limits"] if l["ad_id"] == ad_id and l["latest"]]
    return primary, secondary, cited
