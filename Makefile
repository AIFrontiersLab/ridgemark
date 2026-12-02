.PHONY: install test test-fast lint bench run serve docker clean

install:
	pip install -e ".[dev]"

test:
	python -m pytest

test-fast:
	python -m pytest tests/unit

lint:
	ruff check src tests

bench:
	PYTHONPATH=src python benchmarks/bench_pipeline.py

run:
	PYTHONPATH=src python -m continued_pretraining_pipeline run examples/requests/governed_query.json

serve:
	PYTHONPATH=src python -m continued_pretraining_pipeline serve

docker:
	docker build -t continued-pretraining-pipeline:local .

clean:
	rm -rf .pytest_cache build dist *.egg-info var
