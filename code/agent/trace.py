"""Per-case trace files: code/traces/<case_id>.json."""
import json

from agent.config import TRACES

MAX_RESULT = 2000


def clip(result):
    """A tool result as text, cut to MAX_RESULT characters."""
    return json.dumps(result, ensure_ascii=False)[:MAX_RESULT]


def trace_file(case_id):
    return TRACES / f"{case_id}.json"


def save_trace(trace):
    TRACES.mkdir(parents=True, exist_ok=True)
    path = trace_file(trace["case_id"])
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(trace, ensure_ascii=False, indent=2), encoding="utf-8")
    temporary.replace(path)  # an interrupted run never leaves half a trace


def load_trace(case_id):
    return json.loads(trace_file(case_id).read_text(encoding="utf-8"))
