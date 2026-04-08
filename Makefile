# =========================
# A-MAZE-ING MAKEFILE
# =========================

PYTHON = python3
MAIN = a-maze-ing.py
CONFIG ?= config.txt

.PHONY: all run debug clean lint install help re

all: run

run:
	$(PYTHON) $(MAIN) $(CONFIG)

run-config:
	$(PYTHON) $(MAIN) $(FILE)

debug:
	$(PYTHON) -m pdb $(MAIN) $(CONFIG)

install:
	pip install -r requirements.txt

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +
	find . -type d -name ".pytest_cache" -exec rm -rf {} +
	find . -name "*.pyc" -delete

lint:
	flake8 .
	mypy . --ignore-missing-imports

help:
	@echo "make run            - Run project"
	@echo "make run-config     - Run with custom config (FILE=...)"
	@echo "make debug          - Debug mode"
	@echo "make clean          - Clean cache files"
	@echo "make lint           - Run linters"
	@echo "make install        - Install dependencies"

re: clean