# =========================
# A-MAZE-ING MAKEFILE
# =========================

PYTHON = python3
MAIN = main.py
CONFIG = config.txt

.PHONY: all run debug clean lint re

all: run

run:
	$(PYTHON) $(MAIN) $(CONFIG)

debug:
	$(PYTHON) -m pdb $(MAIN) $(CONFIG)

clean:
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type d -name ".mypy_cache" -exec rm -rf {} +

lint:
	flake8 .
	mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs

re: clean run