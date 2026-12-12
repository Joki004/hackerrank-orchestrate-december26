"""Which report of the same delivery and event is authoritative."""
import re

# Operational and dashboard figures explain demand; they don't replace the reviewed record.
EXPORT = re.compile(r"^(operational|dashboard|session denominator for this dashboard)|dashboard export", re.I)


def precedence(row):
    """Sort key, weakest first: exports, then ordinary reports, then signed reviews; then date."""
    definition = (row.get("measurement_definition") or "").strip()
    if EXPORT.search(definition):
        rank = 0
    elif definition.lower().startswith("signed"):
        rank = 2
    else:
        rank = 1
    return (rank, row["reported_on"],
            [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", row["report_id"])])
