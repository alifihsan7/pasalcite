UV ?= uv

.PHONY: install test up down logs health catalog corpus

install:
	$(UV) sync

test:
	$(UV) run pytest -q

up:
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f api

health:
	curl -s http://localhost:8000/health

# regulation catalog of the HF dataset (metadata columns only)
catalog:
	$(UV) run python -m pasalcite.data catalog

# official PDFs in data/raw/official -> data/verification/pasal.csv (verified rows are never overwritten)
corpus:
	$(UV) run python -m pasalcite.data export
