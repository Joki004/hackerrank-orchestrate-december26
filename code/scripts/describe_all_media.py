"""Describe every file in dataset/media once: python code/scripts/describe_all_media.py"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent import llm  # noqa: E402
from agent.tools.db import DATASET  # noqa: E402
from agent.tools.media import MEDIA_ROOT, cache_file, describe_media  # noqa: E402


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    described, cached, failed = 0, 0, []
    for path in sorted(p for p in MEDIA_ROOT.rglob("*") if p.is_file()):
        if cache_file(path).is_file():
            cached += 1
            continue
        media_path = path.relative_to(DATASET).as_posix()
        result = describe_media(media_path)
        if "error" in result:
            failed.append((media_path, result["error"]))
        else:
            described += 1
            print(f"described {media_path}")

    print(f"described: {described}, already cached: {cached}, failed: {len(failed)}")
    for media_path, error in failed:
        print(f"  {media_path}: {error}")
    usage = llm.usage_summary()
    totals = {k: sum(u[k] for u in usage) for k in ("input_tokens", "output_tokens", "thinking_tokens")}
    print(f"model calls: {len(usage)}, " + ", ".join(f"{k}: {v}" for k, v in totals.items()))


if __name__ == "__main__":
    main()
