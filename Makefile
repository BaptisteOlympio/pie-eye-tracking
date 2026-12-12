RUFF ?= ruff
BAKE ?= docker buildx bake

.PHONY: check check-image fix

## Lint all Python sources with ruff (no changes applied)
check:
	$(RUFF) check .

## Validate the three images' build configuration (Docker build checks, nothing built)
check-image:
	$(BAKE) --call check -- video-service openface-service decision-service

## Apply ruff's safe automatic fixes
fix:
	$(RUFF) check --fix .
