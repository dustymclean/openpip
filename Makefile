.PHONY: install run test list-connectors list-inbox compare-example smoke

install:
	python3 -m venv .venv
	. .venv/bin/activate && pip install --upgrade pip && pip install -r requirements.txt

run:
	. .venv/bin/activate && python -m agent.openpip "What can you do?"

test:
	. .venv/bin/activate && pytest

list-connectors:
	. .venv/bin/activate && python -m agent.openpip --list-connectors

list-inbox:
	. .venv/bin/activate && python -m agent.openpip --tool list_inbox

compare-example:
	. .venv/bin/activate && python -m agent.openpip --tool compare_tables --old example_old.csv --new example_new.csv --key sku

smoke:
	bash scripts/smoke_test.sh
