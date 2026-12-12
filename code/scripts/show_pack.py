"""Print one case's evidence pack: python code/scripts/show_pack.py case_01"""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from agent.evidence import build_pack  # noqa: E402


def main():
    if len(sys.argv) != 2:
        sys.exit("usage: python code/scripts/show_pack.py <case_id>")
    sys.stdout.reconfigure(encoding="utf-8")
    try:
        pack = build_pack(sys.argv[1])
    except ValueError as error:
        sys.exit(str(error))
    print(json.dumps(pack, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
