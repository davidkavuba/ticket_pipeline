# Privacy and rebuild check

Checked 2026-12-23 against the available project documentation and local monthly files. The BRD itself was not present in this checkout. The design and decision log identify `CUST_NAME` and `PHONE` as fields excluded from analytics. They allow customer IDs for repeat-ticket analysis.

## Personal data search

- Searched tracked project text, dashboard files, and the workspace `outputs` folder for `CUST_NAME`, `PHONE`, `ADDRESS`, and `EMAIL`.
- Field-name references remain in loader code and documentation. Test fixtures contain fictional example names and phone numbers. These are schema/test references, not customer records.
- The dashboard directory has no exported ticket data. Its `app.py` is empty. The root dashboard uses fictional demonstration counts.
- The workspace `outputs` folder had no files during this check.
- Checked every table schema in the rebuilt DuckDB database. None contains name, phone, address, or email columns. `customer_id` remains in the fact table as allowed by the design. Raw CSVs remain under `data/raw/`.
- Rebuilt clean monthly Parquet files after excluding name, phone, address, and email columns. Their schemas contain none of those columns.

## Rebuild

Updated `make run` to call `python -m pipeline.run`, which ingests all monthly CSVs and builds the analytical tables.

Ran the pipeline from a missing database using the 12 local monthly CSV files. It completed without errors and created all eight tables: `tickets_clean`, `tickets_quarantine`, `ingest_run_log`, `dim_category`, `dim_area`, `dim_calendar`, `fact_tickets`, and `daily_tickets`. The five analytical tables were non-empty. The load log contains 12 monthly runs.

Rebuild command: `python -m pipeline.run` (equivalent to `make run` where `make` is installed).
