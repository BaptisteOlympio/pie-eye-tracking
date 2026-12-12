RUFF ?= ruff

.PHONY: check fix

## Lint all Python sources with ruff (no changes applied)
check:
	$(RUFF) check .

## Apply ruff's safe automatic fixes
fix:
	$(RUFF) check --fix .
