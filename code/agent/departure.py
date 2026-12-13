"""Is the reason given for leaving the ranking a condition at all?

The ranking already applies scope caps, ad limits and pending results, and a report that credits
an ad is a claim to check against the delivery results, so none of these can justify a departure.
"""
import re

from agent.config import DEPARTURE

CONSTRAINT_TYPES = ("shared_cap", "single_block", "full_budget_alternatives", "audit_floor",
                    "min_outcomes", "approved_creative", "other")
_REPORT = r"(?:deck|dashboard|report|readout|account team)"
_CREDIT = re.compile(rf"\b{_REPORT}\b.*\bcredit|\bcredit(?:s|ed)?\b.*\b{_REPORT}\b|\b(?:explicitly|specifically) credit",
                     re.IGNORECASE)
# Only the amount: ad limit reasons also hold signed creative conditions, which are constraints.
_AD_CAP = re.compile(r"\bcapped at\b", re.IGNORECASE)
_PENDING = re.compile(r"\bpending\b|not yet (?:settled|reported|available)", re.IGNORECASE)


def reason_sentence(rationale):
    """The sentence that starts with the departure phrase, or "" if there is none."""
    start = str(rationale).lower().find(DEPARTURE.lower())
    if start < 0:
        return ""
    return re.split(r"(?<=\.)\s+(?=[A-Z])", str(rationale)[start:])[0]


def unbacked_reason(plan):
    """Why the plan's departure isn't backed by a listed constraint, or None if it is."""
    sentence = reason_sentence(plan.get("rationale"))
    if not sentence:
        return "no reason sentence"
    kinds = [c.get("type") for c in plan.get("constraints") or []]
    if not any(kind in CONSTRAINT_TYPES for kind in kinds):
        return "no constraint of a listed type"
    if _CREDIT.search(sentence):
        return "a report that credits an ad is a claim to check against delivery results, not a constraint"
    if _AD_CAP.search(sentence) and "shared_cap" not in kinds:
        return "the ranking already applies ad limits, so a cap is not a reason to fund another ad"
    if _PENDING.search(sentence):
        return "the ranking already leaves out pending results, so a pending result is not a reason"
    return None
