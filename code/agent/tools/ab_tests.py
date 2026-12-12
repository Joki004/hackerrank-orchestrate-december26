"""get_ab_test: both arms of a completed comparison, with each arm's results at as_of."""
from agent.tools.calculate import cost_per_outcome, rate_pct
from agent.tools.db import query, query_in
from agent.tools.reports import precedence


def list_ab_tests(delivery_ids, as_of):
    """Comparison IDs that involve any of these deliveries and were reported by as_of."""
    rows = query_in("ab_tests", "ab_tests", "delivery_id", list(delivery_ids))
    return sorted({r["comparison_id"] for r in rows if r["reported_on"] <= as_of})


def get_ab_test(comparison_id, as_of):
    """Arms of one comparison, each with its delivery, outcomes and secondary reports.

    Returns {"error", "hint"} instead of raising when the comparison can't be used.
    """
    arms = query("ab_tests", "SELECT * FROM ab_tests WHERE comparison_id = ?", (comparison_id,))
    if not arms:
        return {"error": "comparison_not_found", "hint": "Use an ID from ab_tests_available in the pack."}
    if any(a["reported_on"] > as_of for a in arms):
        return {"error": "not_reported_by_as_of", "hint": "This comparison was reported after the cutoff; don't use it."}

    result = {"comparison_id": comparison_id, "reported_on": max(a["reported_on"] for a in arms), "arms": []}
    for arm in sorted(arms, key=lambda a: a["arm_id"]):
        delivery = (query("delivery_report", "SELECT * FROM delivery_report WHERE delivery_id = ?",
                          (arm["delivery_id"],)) or [{}])[0]
        outcomes = [r for r in query("outcome_reports", "SELECT * FROM outcome_reports WHERE delivery_id = ?",
                                     (arm["delivery_id"],)) if r["reported_on"] <= as_of]
        secondary = [r for r in query("secondary_reports", "SELECT * FROM secondary_reports WHERE delivery_id = ?",
                                      (arm["delivery_id"],)) if r["reported_on"] <= as_of]
        result["arms"].append({
            "arm_id": arm["arm_id"],
            "delivery_id": arm["delivery_id"],
            "ad_id": delivery.get("ad_id"),
            "scope_id": delivery.get("scope_id"),
            "spend_usd": delivery.get("spend_usd"),
            "assignment_method": arm["assignment_method"],
            "changed_element": arm["changed_element"],
            "held_fixed": arm["held_fixed"],
            "outcome_reports": outcomes,
            "secondary_reports": secondary,
            "summary": _summary(delivery.get("spend_usd"), outcomes, secondary),
        })
    return result


def _summary(spend, outcomes, secondary):
    """Convenience numbers per arm, from the newest settled reports."""
    settled = sorted((r for r in outcomes if r["stage"] == "outcome" and r["count"] is not None),
                     key=precedence)
    qualifying = settled[-1]["count"] if settled else None
    sec = [r for r in secondary if r["numerator"] is not None]
    rate = rate_pct(sec[-1]["numerator"], sec[-1]["denominator"]) if sec else None
    return {
        "qualifying_outcomes": qualifying,
        "cost_per_outcome": cost_per_outcome(spend, qualifying),
        "secondary_rate_pct": rate,
        "secondary_pending": bool(secondary) and not sec,
    }