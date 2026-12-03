from pathlib import Path
from typing import Literal

import yaml
from pydantic import BaseModel, ConfigDict

CONFIG_PATH = Path(__file__).resolve().parents[2] / "config.yaml"


class _Strict(BaseModel):
    # forbid unknown keys so a typo in an experiment override fails loudly instead of being ignored
    model_config = ConfigDict(extra="forbid")


class Chunking(_Strict):
    strategy: Literal["fixed", "pasal"]
    size: int | None = None
    overlap: int | None = None
    breadcrumb: bool = False


class Embedding(_Strict):
    model: str | None = None


class Retrieval(_Strict):
    mode: Literal["none", "dense", "hybrid"]
    top_k: int | None = None
    rrf_k: int | None = None


class LLM(_Strict):
    model: str | None = None
    temperature: float = 0.0
    judge_model: str | None = None
    calculator: bool = False


class Experiment(_Strict):
    name: str
    chunking: Chunking
    embedding: Embedding
    retrieval: Retrieval
    llm: LLM


def _merge(base: dict, override: dict) -> dict:
    out = dict(base)
    for key, value in override.items():
        out[key] = _merge(base[key], value) if isinstance(value, dict) and isinstance(base.get(key), dict) else value
    return out


def load_experiment(name: str, path: Path = CONFIG_PATH) -> Experiment:
    raw = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    experiments = raw["experiments"]
    if name not in experiments:
        raise KeyError(f"unknown experiment {name!r}, available: {sorted(experiments)}")
    return Experiment(name=name, **_merge(raw["defaults"], experiments[name] or {}))


def list_experiments(path: Path = CONFIG_PATH) -> list[str]:
    return list(yaml.safe_load(Path(path).read_text(encoding="utf-8"))["experiments"])
