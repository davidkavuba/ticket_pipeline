"""Rebuild monthly ticket data and all analytical tables in one command."""

from pathlib import Path

from pipeline.build_tables import build_tables
from pipeline.ingest import run_ingest


def main() -> int:
    if run_ingest() != 0:
        return 1
    build_tables(
        db_path=Path("data/clean/civicpulse.duckdb"),
        sql_dir=Path("sql"),
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
