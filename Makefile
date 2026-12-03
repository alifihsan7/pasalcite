UV ?= uv

.PHONY: install test up down logs health catalog corpus eval-check eval-split eval-retrieval eval-generation eval-ragas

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
	$(UV) run python -m pasalcite.ter build

# validate eval/questions.jsonl and print its composition
eval-check:
	$(UV) run python -m pasalcite.evalset check

# give new questions a dev/test split (existing splits never move), then validate
eval-split:
	$(UV) run python -m pasalcite.evalset split

# retrieval metrics for every retrieval experiment -> results/retrieval_<split>.md (SPLIT=dev|test)
SPLIT ?= dev
eval-retrieval:
	$(UV) run python -m pasalcite.retrieval_eval $(SPLIT)

# end-to-end answers + citations + abstention (calls the LLM; responses cached in data/cache/llm)
eval-generation:
	$(UV) run python -m pasalcite.gen_eval $(SPLIT)

# RAGAS faithfulness of the answers from eval-generation (calls the LLM; cached in data/cache/ragas)
eval-ragas:
	$(UV) run python -m pasalcite.ragas_eval $(SPLIT)
