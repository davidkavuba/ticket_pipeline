.PHONY: run ingest test

run:
	python -m pipeline.run

ingest:
	python -m pipeline.ingest

build:
	python -m pipeline.build_tables

test:
	pytest -q
