# The local gates, as CI runs them: `make all` before opening a pull request.

JSCPD = npx --yes jscpd@4.3.0

.PHONY: all format check-format lint typecheck test limits duplication

all: check-format lint typecheck test limits duplication

format:
	ruff format .

check-format:
	ruff format --check .

lint:
	ruff check .

typecheck:
	mypy . .github/scripts

# `pytest`, not `python -m pytest`: the latter puts the root on sys.path, where email.py shadows the standard email.
# Exit code 5 means pytest collected no tests: there are none yet. Drop the allowance with the first test.
test:
	pytest || test $$? -eq 5

limits:
	python .github/scripts/check_limits.py

duplication:
	$(JSCPD) .
