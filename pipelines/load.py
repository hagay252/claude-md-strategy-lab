"""Load a CSV file into a DuckDB table for analytics."""

import argparse
import re
from pathlib import Path

import duckdb
import pandas as pd


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_path", type=Path, help="Path to the source CSV file")
    parser.add_argument(
        "--database",
        type=Path,
        default=Path("data/analytics.duckdb"),
        help="DuckDB database path (default: data/analytics.duckdb)",
    )
    parser.add_argument(
        "--table",
        default="events",
        help="Destination table name (default: events)",
    )
    args = parser.parse_args()

    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", args.table):
        parser.error("--table must be a valid SQL identifier")

    data = pd.read_csv(args.csv_path)
    args.database.parent.mkdir(parents=True, exist_ok=True)

    with duckdb.connect(str(args.database)) as connection:
        connection.register("source_data", data)
        connection.execute(
            f'CREATE OR REPLACE TABLE "{args.table}" AS SELECT * FROM source_data'
        )

    print(f"Loaded {len(data)} rows into {args.database}:{args.table}")


if __name__ == "__main__":
    main()
