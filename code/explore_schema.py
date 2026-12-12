"""Print the schema and 2 sample rows of every table in dataset/*.sqlite (read-only)."""
import sqlite3
import sys
from pathlib import Path

DATASET = Path(__file__).resolve().parent.parent / "dataset"


def describe(db_path):
    print(f"\n=== {db_path.name} ===")
    con = sqlite3.connect(f"{db_path.as_uri()}?mode=ro", uri=True)
    try:
        tables = con.execute(
            "SELECT name FROM sqlite_master WHERE type='table' ORDER BY name"
        ).fetchall()
        for (table,) in tables:
            columns = [row[1] for row in con.execute(f'PRAGMA table_info("{table}")')]
            print(f"\n-- {table}")
            print("columns:", ", ".join(columns))
            for row in con.execute(f'SELECT * FROM "{table}" LIMIT 2'):
                print("  ", dict(zip(columns, row)))
    finally:
        con.close()


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    for path in sorted(DATASET.glob("*.sqlite")):
        describe(path)
