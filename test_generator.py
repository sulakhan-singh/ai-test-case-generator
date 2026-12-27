import pytest
from generator import generate, export

def test_offline_export(monkeypatch, tmp_path):
    monkeypatch.delenv("OPENAI_API_KEY", raising=False)
    cases, mode = generate("Quantity is 0 to 100")
    assert mode == "local templates"
    assert {c.kind for c in cases.cases} == {"positive","negative","boundary","edge"}
    export(cases, tmp_path)
    assert (tmp_path/"cases.csv").exists()

def test_empty_requirement():
    with pytest.raises(ValueError):
        generate(" ")

