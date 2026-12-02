import logging
import os
import urllib.request

from fastapi import FastAPI

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
log = logging.getLogger("pasalcite")

QDRANT_URL = os.environ.get("QDRANT_URL", "http://localhost:6333")

app = FastAPI(title="PasalCite")


@app.get("/health")
def health() -> dict:
    try:
        with urllib.request.urlopen(f"{QDRANT_URL}/readyz", timeout=2) as resp:
            qdrant = "ok" if resp.status == 200 else f"status {resp.status}"
    except OSError as exc:
        log.warning("qdrant unreachable: %s", exc)
        qdrant = "unreachable"
    return {"api": "ok", "qdrant": qdrant}
