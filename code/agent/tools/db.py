"""Read-only access to the SQLite files in dataset/."""
import sqlite3
from contextlib import closing
from pathlib import Path

DATASET = Path(__file__).resolve().parents[3] / "dataset"


def query(database, sql, params=()):
    """Run parameterised SQL on dataset/<database>.sqlite and return dict rows."""
    uri = f"{(DATASET / f'{database}.sqlite').as_uri()}?mode=ro"
    with closing(sqlite3.connect(uri, uri=True)) as con:
        con.row_factory = sqlite3.Row
        return [dict(row) for row in con.execute(sql, params)]


def query_in(database, table, column, values):
    """All rows of `table` whose `column` is one of `values`.

    `table` and `column` are identifiers written in code, never user input.
    """
    if not values:
        return []
    marks = ",".join("?" * len(values))
    sql = f'SELECT * FROM "{table}" WHERE "{column}" IN ({marks})'
    return query(database, sql, tuple(values))
