.PHONY: validate structure sync ledger export lint test

validate:
	uv run --locked python -m scripts.validate_repo

structure:
	uv run --locked python -m scripts.validate_repo --structure-only

sync:
	uv run --locked python -m scripts.sync_roadmap

ledger:
	uv run --locked python -m scripts.build_ledger

export:
	uv run --locked python -m scripts.export_articles

lint:
	uv run --locked ruff check scripts tools tests
	uv run --locked ruff format --check scripts tools tests

test:
	uv run --locked python -m pytest
