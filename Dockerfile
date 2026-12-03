FROM python:3.11-slim
COPY --from=ghcr.io/astral-sh/uv:0.13.12 /uv /usr/local/bin/uv
WORKDIR /app

# deps first so code edits don't reinstall them
COPY pyproject.toml uv.lock ./
RUN uv sync --frozen --no-dev --no-install-project

COPY README.md config.yaml ./
COPY src ./src
COPY data/verification ./data/verification
COPY data/ter.json ./data/ter.json
RUN uv sync --frozen --no-dev

EXPOSE 8000
CMD ["uv", "run", "--no-sync", "uvicorn", "pasalcite.api:app", "--host", "0.0.0.0", "--port", "8000"]
