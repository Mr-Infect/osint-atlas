PYTHON ?= .venv/bin/python
PYTEST ?= .venv/bin/pytest
RUFF ?= .venv/bin/ruff
MYPY ?= .venv/bin/mypy
MKDOCS ?= .venv/bin/mkdocs

.PHONY: help install test lint typecheck validate docs check clean

help:
	@echo "OSINT-ATLAS targets:"
	@echo "  install    Install package in editable mode into .venv"
	@echo "  lint       Run Ruff linter and format check"
	@echo "  typecheck  Run strict mypy checks"
	@echo "  test       Run pytest suite"
	@echo "  validate   Validate curriculum map, datasets, and assessments"
	@echo "  docs       Build static MkDocs site with --strict"
	@echo "  check      Run lint, typecheck, test, validate, and docs"
	@echo "  clean      Remove build/site/cache artifacts"

install:
	.venv/bin/pip install --no-build-isolation -e .

lint:
	$(RUFF) check tools tests
	$(RUFF) format --check tools tests

typecheck:
	$(MYPY) tools

test:
	$(PYTEST)

validate:
	$(PYTHON) -m osint_atlas.curriculum_validator --repo-root .

docs:
	$(PYTHON) -m osint_atlas.docs_sync --repo-root .
	$(MKDOCS) build --strict

check: lint typecheck test validate docs

clean:
	rm -rf site .pytest_cache .mypy_cache .ruff_cache build dist *.egg-info
