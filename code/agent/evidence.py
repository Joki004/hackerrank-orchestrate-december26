"""Build the starting evidence pack for one case, applying the as_of rules."""
import csv
import re

from agent.recommend import recommend
from agent.tools.ab_tests import list_ab_tests
from agent.tools.calculate import cost_per_outcome, meets_limit, rate_pct
from agent.tools.db import DATASET, query, query_in
from agent.tools.reports import precedence
from agent.tools.video import list_video_deliveries

# sample_output.csv holds known answers and is deliberately not listed.
REQUEST_FILES = ("marketing_requests.csv", "sample_marketing_requests.csv")
NUMERIC_FIELDS = ("budget_usd", "outcome_value_usd", "incentive_cost_usd", "secondary_limit_pct")


def build_pack(case_id):
    request = _load_request(case_id)
    as_of = request["as_of"]
    campaign_id = request["campaign_id"]

    scopes = query("case_scopes", "SELECT * FROM case_scopes WHERE case_id = ?", (case_id,))
    scopes.sort(key=lambda row: _natural(row["scope_id"]))
    scope_ids = [row["scope_id"] for row in scopes]

    deliveries = [
        row
        for row in query_in("delivery_report", "delivery_report", "scope_id", scope_ids)
        if row["delivery_date"] <= as_of
    ]
    _sort(deliveries, "delivery_date", "delivery_id")
    delivery_ids = [row["delivery_id"] for row in deliveries]

    outcomes = _reports("outcome_reports", delivery_ids, "count", "event", as_of)
    secondary = _reports("secondary_reports", delivery_ids, "numerator", "metric", as_of)
    limits = _ad_limits(scope_ids, as_of)

    for delivery in deliveries:
        delivery_id = delivery["delivery_id"]
        delivery["outcome_reports"] = [r for r in outcomes if r["delivery_id"] == delivery_id]
        delivery["secondary_reports"] = [r for r in secondary if r["delivery_id"] == delivery_id]

    for scope in scopes:
        scope_id = scope["scope_id"]
        scope["deliveries"] = [d for d in deliveries if d["scope_id"] == scope_id]
        scope["ad_limits"] = [r for r in limits if r["scope_id"] == scope_id]

    ads = query("ads", "SELECT * FROM ads WHERE campaign_id = ?", (campaign_id,))
    ads.sort(key=lambda row: _natural(row["ad_id"]))

    peers = _peer_deliveries(request, ads, set(delivery_ids), as_of)
    peer_ids = [row["delivery_id"] for row in peers]

    for delivery in deliveries + peers:
        delivery["computed"] = _computed(delivery, request)

    pack = {
        "request": request,
        "campaign_brief": _load_brief(campaign_id),
        "scopes": scopes,
        "ads": ads,
        # Benchmarks and ideas only: never fundable.
        "peer_deliveries": peers,
        # Pointers for the agent's tools: what extra evidence exists for this case.
        "ab_tests_available": list_ab_tests(delivery_ids, as_of),
        "video_segments_available": list_video_deliveries(delivery_ids + peer_ids, as_of),
    }
    pack["recommendation"] = recommend(pack)
    return pack


def _computed(delivery, request):
    """Standard figures for one delivery, so the model doesn't have to calculate them."""
    outcome = _latest(delivery["outcome_reports"], "event", request["success_event"])
    secondary = _latest(delivery["secondary_reports"], "metric", request["secondary_metric"])
    count = outcome.get("count")
    rate = rate_pct(secondary.get("numerator"), secondary.get("denominator"))
    return {
        "cost_per_outcome": {
            "value_usd": cost_per_outcome(delivery["spend_usd"], count),
            "spend_usd": delivery["spend_usd"],
            "outcomes": count,
            "status": outcome.get("status", "unavailable"),
            "outcome_report_id": outcome.get("report_id"),
        },
        "secondary": {
            "metric": request["secondary_metric"],
            "rate_percent": rate,
            "numerator": secondary.get("numerator"),
            "denominator": secondary.get("denominator"),
            "status": secondary.get("status", "unavailable"),
            "meets_limit": meets_limit(rate, request["secondary_operator"], request["secondary_limit_pct"]),
            "secondary_report_id": secondary.get("report_id"),
        },
    }


def _latest(reports, key, value):
    return next((r for r in reports if r["latest"] and r[key] == value), {})


def _peer_deliveries(request, ads, in_scopes, as_of):
    """Deliveries of the campaign's peer ads, plus any delivery the question names."""
    peer_ads = [a["ad_id"] for a in ads if a["ad_source"] != "campaign"]
    named = re.findall(r"delivery_\d+", request["question"])
    rows = query_in("delivery_report", "delivery_report", "ad_id", peer_ads)
    rows += query_in("delivery_report", "delivery_report", "delivery_id", named)
    found = {
        row["delivery_id"]: row
        for row in rows
        if row["delivery_date"] <= as_of and row["delivery_id"] not in in_scopes
    }
    deliveries = list(found.values())
    _sort(deliveries, "delivery_date", "delivery_id")

    delivery_ids = [row["delivery_id"] for row in deliveries]
    outcomes = _reports("outcome_reports", delivery_ids, "count", "event", as_of)
    secondary = _reports("secondary_reports", delivery_ids, "numerator", "metric", as_of)
    scope_ids = [row["scope_id"] for row in deliveries]
    scopes = {s["scope_id"]: s for s in query_in("case_scopes", "case_scopes", "scope_id", scope_ids)}
    sources = {a["ad_id"]: a["ad_source"] for a in ads}

    for delivery in deliveries:
        scope = scopes.get(delivery["scope_id"], {})
        delivery["ad_source"] = sources.get(delivery["ad_id"])
        for field in ("region", "audience", "platform"):
            delivery[field] = scope.get(field)
        delivery_id = delivery["delivery_id"]
        delivery["outcome_reports"] = [r for r in outcomes if r["delivery_id"] == delivery_id]
        delivery["secondary_reports"] = [r for r in secondary if r["delivery_id"] == delivery_id]
    return deliveries


def _load_request(case_id):
    for name in REQUEST_FILES:
        with open(DATASET / name, encoding="utf-8-sig", newline="") as handle:
            for row in csv.DictReader(handle):
                if row["case_id"] == case_id:
                    for field in NUMERIC_FIELDS:
                        row[field] = float(row[field]) if row[field] else None
                    return row
    raise ValueError(f"Unknown case_id: {case_id}")


def _load_brief(campaign_id):
    pattern = re.compile(rf"\*\*Campaign ID\*\*\s*`{re.escape(campaign_id)}`")
    for path in sorted((DATASET / "campaign_briefs").glob("*.md")):
        text = path.read_text(encoding="utf-8-sig")
        if pattern.search(text):
            return text
    raise ValueError(f"No campaign brief for {campaign_id}")


def _reports(table, delivery_ids, value_column, group_column, as_of):
    """Usable reports (reported_on <= as_of) with status and latest flags."""
    rows = [
        row
        for row in query_in(table, table, "delivery_id", delivery_ids)
        if row["reported_on"] <= as_of
    ]
    _sort(rows, "reported_on", "report_id")
    for row in rows:
        if row[value_column] is None and row["settles_on"]:
            row["status"] = "pending"
            row["expected_date"] = row["settles_on"]
        else:
            row["status"] = "confirmed"
    # "latest" means authoritative: a newer export never replaces a signed record.
    _mark_latest(sorted(rows, key=precedence), ("delivery_id", group_column))
    return rows


def _ad_limits(scope_ids, as_of):
    """Limits both published and in effect by as_of."""
    rows = [
        row
        for row in query_in("ad_limits", "ad_limits", "scope_id", scope_ids)
        if row["effective_on"] <= as_of and row["reported_on"] <= as_of
    ]
    rows.sort(key=lambda r: (r["effective_on"], r["reported_on"], _natural(r["limit_id"])))
    _mark_latest(rows, ("scope_id", "ad_id"))
    return rows


def _mark_latest(rows, key_columns):
    """Flag the last row of each group; `rows` must already be sorted oldest first."""
    newest = {tuple(row[c] for c in key_columns): row for row in rows}
    for row in rows:
        row["latest"] = row is newest[tuple(row[c] for c in key_columns)]


def _sort(rows, date_column, id_column):
    rows.sort(key=lambda row: (row[date_column], _natural(row[id_column])))


def _natural(identifier):
    """Sort key that puts report_99 before report_100."""
    return [int(part) if part.isdigit() else part for part in re.split(r"(\d+)", identifier)]