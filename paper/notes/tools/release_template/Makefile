PY := uv run python

.DEFAULT_GOAL := help
.PHONY: help setup data test

help:  ## list targets
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | \
		awk 'BEGIN{FS=":.*?## "}{printf "  %-8s %s\n",$$1,$$2}'

setup:  ## install the project and its development dependencies
	uv sync --extra dev

data:  ## download BIRD and Spider, rebuild the processed data and the client partitions
	$(PY) scripts/rebuild_data.py --download

test:  ## run the test suite (CPU, no data needed)
	uv run pytest -q
