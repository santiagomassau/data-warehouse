"""Run every local check: parse for Snowflake, build on DuckDB, lint, compare metrics.

Usage (from the repo root): uv run python scripts/verify.py
"""

import csv
import os
import subprocess
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

import duckdb

ROOT = Path(__file__).resolve().parent.parent
DBT_DIR = ROOT / "dbt"
DATABASE = DBT_DIR / "target" / "local.duckdb"
METRIC_CSV = DBT_DIR / "target" / "metric_check.csv"

# PYTHONUTF8 is required on Windows: without it `mf query` fails.
ENV = os.environ | {"DBT_PROFILES_DIR": str(DBT_DIR), "DUCKDB_PATH": str(DATABASE), "PYTHONUTF8": "1"}


def run(*command: str) -> None:
    print(f"\n>>> {' '.join(command)}", flush=True)
    subprocess.run(command, cwd=DBT_DIR, env=ENV, check=True)


def as_rows(records) -> list[tuple[date, Decimal]]:
    return [(date.fromisoformat(str(month)[:10]), Decimal(str(value))) for month, value in records]


def check_metrics() -> None:
    METRIC_CSV.unlink(missing_ok=True)
    run("mf", "query", "--metrics", "smoke_total_amount", "--group-by", "metric_time__month",
        "--order", "metric_time__month", "--csv", str(METRIC_CSV))
    with METRIC_CSV.open(newline="", encoding="utf-8") as handle:
        records = [row for row in csv.reader(handle) if row]
    semantic = as_rows(records[1:])

    sql = (ROOT / "scripts" / "check_metrics.sql").read_text(encoding="utf-8")
    with duckdb.connect(str(DATABASE), read_only=True) as connection:
        expected = as_rows(connection.execute(sql).fetchall())

    if not expected or semantic != expected:
        sys.exit(f"Metric mismatch.\nSemantic layer: {semantic}\nHand-written SQL: {expected}")
    print(f"Metric matches hand-written SQL: {len(expected)} rows.")


if __name__ == "__main__":
    DATABASE.parent.mkdir(exist_ok=True)
    run("dbt", "parse", "--target", "snowflake", "--target-path", "target/snowflake", "--no-partial-parse")
    run("dbt", "build")
    run("sqlfluff", "lint", "models", "macros")
    check_metrics()
    print("\nAll checks passed.")
