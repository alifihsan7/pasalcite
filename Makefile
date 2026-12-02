UV ?= uv

.PHONY: install test up down logs health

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
