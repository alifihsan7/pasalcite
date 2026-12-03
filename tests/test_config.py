import pytest
from pydantic import ValidationError

from pasalcite.config import list_experiments, load_experiment


def test_all_experiments_in_repo_config_load():
    names = list_experiments()
    assert names == ["no_retrieval", "fixed_dense", "pasal_dense", "pasal_breadcrumb", "pasal_hybrid", "pasal_calc"]
    for name in names:
        assert load_experiment(name).name == name


def test_override_merges_without_dropping_sibling_keys():
    exp = load_experiment("pasal_hybrid")
    assert exp.retrieval.mode == "hybrid"
    assert exp.chunking.breadcrumb is True
    assert exp.chunking.strategy == "pasal"  # untouched default survives the nested merge


def test_unknown_experiment_raises():
    with pytest.raises(KeyError):
        load_experiment("does_not_exist")


def test_typo_in_override_is_rejected(tmp_path):
    cfg = tmp_path / "config.yaml"
    cfg.write_text(
        "defaults: {chunking: {strategy: pasal}, embedding: {}, retrieval: {mode: dense}, llm: {}}\n"
        "experiments: {bad: {retrieval: {topk: 5}}}\n",
        encoding="utf-8",
    )
    with pytest.raises(ValidationError):
        load_experiment("bad", path=cfg)
