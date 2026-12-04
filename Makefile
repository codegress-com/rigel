PYTHON ?= $(shell for python in python3 python3.15 python3.14 python3.13 python3.12 python3.11; do if "$$python" -c 'import sys; sys.exit(sys.version_info < (3, 11))' >/dev/null 2>&1; then printf '%s' "$$python"; break; fi; done)
ifeq ($(strip $(PYTHON)),)
$(error Python 3.11 or newer is required. Set PYTHON to its executable.)
endif
RIGEL := $(PYTHON) -m rigel.cli

.DEFAULT_GOAL := help
.PHONY: help doctor install run dev build lint test docs cve licenses check-cve check-licenses verify

help:
	@$(RIGEL) --help
	@echo "Development: make doctor install run build lint test docs cve licenses verify"

doctor:
	@$(RIGEL) doctor

install:
	@$(PYTHON) -c 'import sys; assert sys.version_info >= (3, 11), "Python 3.11 or newer is required"'
	@echo "Rigel has no third-party Python runtime dependencies."

run dev:
	@$(RIGEL) $(ARGS)

build:
	@$(PYTHON) -m compileall -q rigel

lint:
	@$(RIGEL) validate-catalog
	@git diff --check
	@git diff --cached --check

test:
	@$(PYTHON) -m unittest discover -s tests -v

docs:
	@$(RIGEL) check-docs .

cve check-cve:
	@$(RIGEL) self-check cve

licenses check-licenses:
	@$(RIGEL) self-check licenses

verify: doctor build lint test docs cve licenses
