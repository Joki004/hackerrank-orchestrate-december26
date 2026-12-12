
"""Small, pure calculation helpers so the model never does arithmetic in its head.

Every function returns None when the inputs can't support a result
(missing value, zero denominator) instead of raising.
"""
import math


def _num(x):
    return None if x is None else float(x)


def cost_per_outcome(spend, outcomes):
    """Spend divided by qualifying outcomes, in USD (2 decimals)."""
    spend, outcomes = _num(spend), _num(outcomes)
    if spend is None or not outcomes:
        return None
    return round(spend / outcomes, 2)


def rate_pct(numerator, denominator):
    """Numerator / denominator as a percentage (2 decimals)."""
    numerator, denominator = _num(numerator), _num(denominator)
    if numerator is None or not denominator:
        return None
    return round(numerator / denominator * 100, 2)


def meets_limit(value, operator, limit):
    """True/False against the request's operator; equality passes. None if value unknown."""
    value, limit = _num(value), _num(limit)
    if value is None or limit is None:
        return None
    if operator == "<=":
        return value <= limit
    if operator == ">=":
        return value >= limit
    raise ValueError(f"Unknown operator: {operator!r}")


def project_outcomes(budget, hist_spend, hist_outcomes):
    """Whole outcomes a budget buys at the historical rate, rounded down."""
    budget, hist_spend, hist_outcomes = _num(budget), _num(hist_spend), _num(hist_outcomes)
    if budget is None or not hist_spend or hist_outcomes is None:
        return None
    return math.floor(budget / hist_spend * hist_outcomes + 1e-9)


def net_value(outcomes, value_per_outcome, incentive, spend):
    """Outcomes x (value - incentive) - spend, in USD (2 decimals)."""
    outcomes, value_per_outcome = _num(outcomes), _num(value_per_outcome)
    incentive, spend = _num(incentive) or 0.0, _num(spend) or 0.0
    if outcomes is None or value_per_outcome is None:
        return None
    return round(outcomes * (value_per_outcome - incentive) - spend, 2)


def total(values):
    """Sum of a list of numbers (2 decimals). None if empty or any value is missing."""
    if not values or any(v is None for v in values):
        return None
    return round(sum(float(v) for v in values), 2)


def difference(a, b):
    """a - b (2 decimals): leftover budget, or a gap in percentage points."""
    a, b = _num(a), _num(b)
    if a is None or b is None:
        return None
    return round(a - b, 2)
