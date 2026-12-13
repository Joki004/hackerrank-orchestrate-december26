"""Value per qualifying outcome that the question itself states for each ad."""
import re

_TERM = re.compile(r"\$(\d+(?:,\d{3})*(?:\.\d+)?)(?: per qualifying \w+)? for (ad_\d+)")
_EFFECTIVE = re.compile(r"effective on (\d{4}-\d{2}-\d{2})")


def question_values(request):
    """{ad_id: USD} from contribution or value terms in the question, in force at as_of."""
    question = str(request.get("question"))
    if not re.search(r"\bcontribution\b|\bvalue\b", question, re.IGNORECASE):
        return {}
    dates = _EFFECTIVE.findall(question)
    if any(date > str(request.get("as_of")) for date in dates):
        return {}
    return {ad_id: float(value.replace(",", "")) for value, ad_id in _TERM.findall(question)}


def outcome_value(request, ad_id):
    """The ad's stated value per outcome, else the request's."""
    return question_values(request).get(ad_id, request.get("outcome_value_usd"))
