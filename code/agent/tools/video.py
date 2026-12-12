"""get_video_segments: playback and CTA engagement by timestamp range for one delivery."""
from agent.tools.db import query, query_in


def list_video_deliveries(delivery_ids, as_of):
    """Delivery IDs that have segment metrics reported by as_of."""
    rows = query_in("video_segment_metrics", "video_segment_metrics", "delivery_id", list(delivery_ids))
    return sorted({r["delivery_id"] for r in rows if r["reported_on"] <= as_of})


def get_video_segments(delivery_id, as_of):
    """Segments in time order with retention and CTA clicks per 100 playbacks at segment start."""
    rows = [r for r in query("video_segment_metrics",
                             "SELECT * FROM video_segment_metrics WHERE delivery_id = ?", (delivery_id,))
            if r["reported_on"] <= as_of]
    if not rows:
        return {"error": "no_segments", "hint": "Use a delivery from video_segments_available in the pack."}
    rows.sort(key=lambda r: r["segment_start_ms"])
    segments = []
    for r in rows:
        start = r["playbacks_at_start"] or 0
        segments.append({
            "segment_report_id": r["segment_report_id"],
            "window": f"{_ts(r['segment_start_ms'])}–{_ts(r['segment_end_ms'])}",
            "start_ms": r["segment_start_ms"],
            "end_ms": r["segment_end_ms"],
            "playbacks_at_start": r["playbacks_at_start"],
            "playbacks_at_end": r["playbacks_at_end"],
            "retention_pct": round(r["playbacks_at_end"] / start * 100, 2) if start else None,
            "cta_clicks": r["cta_clicks"],
            "cta_clicks_per_100_playbacks": round(r["cta_clicks"] / start * 100, 2) if start else None,
            "reported_on": r["reported_on"],
        })
    return {"delivery_id": delivery_id, "segments": segments}


def _ts(ms):
    seconds = (ms or 0) // 1000
    return f"{seconds // 60:02d}:{seconds % 60:02d}"