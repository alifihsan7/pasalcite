"""OpenAI-compatible chat client for the 9router gateway, with an on-disk response cache.

Every response is cached by (model, temperature, messages), so rerunning an eval costs nothing and gives
the same answers. Delete data/cache/llm/ to force fresh calls.
"""

import hashlib
import json
import os
import time
import urllib.error
import urllib.request

from pasalcite.data import ROOT

CACHE = ROOT / "data" / "cache" / "llm"


def _env() -> dict:
    env = {}
    path = ROOT / ".env"
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if "=" in line and not line.lstrip().startswith("#"):
                k, v = line.split("=", 1)
                env[k.strip()] = v.strip().strip('"').strip("'")
    env.update({k: v for k, v in os.environ.items() if k.startswith("LLM_")})
    return env


def chat(messages: list[dict], model: str, temperature: float = 0.0, json_mode: bool = True,
         retries: int = 4) -> str:
    body = {"model": model, "messages": messages, "temperature": temperature}
    if json_mode:
        body["response_format"] = {"type": "json_object"}
    key = hashlib.sha256(json.dumps(body, sort_keys=True, ensure_ascii=False).encode()).hexdigest()
    path = CACHE / f"{key}.json"
    if path.exists():
        return json.loads(path.read_text(encoding="utf-8"))["content"]

    env = _env()
    if not env.get("LLM_BASE_URL") or not env.get("LLM_API_KEY"):
        raise RuntimeError("set LLM_BASE_URL and LLM_API_KEY in .env")
    req = urllib.request.Request(
        env["LLM_BASE_URL"].rstrip("/") + "/chat/completions", data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {env['LLM_API_KEY']}", "Content-Type": "application/json"},
    )
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(req, timeout=180) as resp:
                data = json.load(resp)
            break
        except (urllib.error.HTTPError, urllib.error.URLError, TimeoutError) as e:
            transient = not isinstance(e, urllib.error.HTTPError) or e.code in (429, 500, 502, 503, 504)
            if attempt == retries or not transient:
                raise
            time.sleep(2 ** attempt * 5)
    content = data["choices"][0]["message"]["content"]
    CACHE.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps({"request": body, "content": content, "usage": data.get("usage")},
                               ensure_ascii=False), encoding="utf-8")
    return content
