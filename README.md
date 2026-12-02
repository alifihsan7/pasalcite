# PasalCite

Structure-aware hybrid RAG for Indonesian tax QA (freelancers and UMKM) that cites the exact pasal behind every answer.

Work in progress. Full write-up, results table and related work land at the end of the project.

## Quickstart

```bash
cp .env.example .env   # fill in LLM_BASE_URL and LLM_API_KEY
make install           # uv sync
make test
make up                # qdrant + api
make health
```

All experiment parameters live in [config.yaml](config.yaml).
