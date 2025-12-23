SHELL := /bin/bash

.PHONY: init lint format test help clean

help:
	@echo "Available targets:"
	@echo "  init       - Initialize the project with UV"
	@echo "  lint       - Run Ruff linter"
	@echo "  format     - Format code with Ruff"
	@echo "  test       - Run tests"
	@echo "  clean      - Clean up generated files"

init:
	@command -v uv >/dev/null 2>&1 || { echo "UV not found. Installing..."; curl -LsSf https://astral.sh/uv/install.sh | sh; }
	uv sync

lint:
	uv run ruff check . --fix

format:
	uv run ruff format .

test:
	@echo "Running tests..."
	python -m pytest tests/ -v

clean:
	find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .pytest_cache -exec rm -rf {} + 2>/dev/null || true
	find . -type d -name .ruff_cache -exec rm -rf {} + 2>/dev/null || true
	rm -rf .venv/

.PHONY: dev
dev: init lint format
	@echo "Project setup complete!"
