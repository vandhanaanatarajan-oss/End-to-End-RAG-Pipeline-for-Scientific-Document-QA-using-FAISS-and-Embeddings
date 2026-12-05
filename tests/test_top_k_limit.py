"""The top_k cap is enforced consistently by the schema, the API and the config."""
import importlib
import sys
import types

import pytest
from pydantic import ValidationError

from app.retrieval import MAX_TOP_K
from app.schemas import QuestionRequest


def test_schema_default_is_five():
    assert QuestionRequest(question="x").top_k == 5


@pytest.mark.parametrize("k", [1, 5, MAX_TOP_K])
def test_schema_accepts_values_in_range(k):
    assert QuestionRequest(question="x", top_k=k).top_k == k


@pytest.mark.parametrize("k", [0, -3, MAX_TOP_K + 1, 999])
def test_schema_rejects_values_out_of_range(k):
    with pytest.raises(ValidationError):
        QuestionRequest(question="x", top_k=k)


def test_schema_limit_is_documented_in_openapi_description():
    field = QuestionRequest.model_json_schema()["properties"]["top_k"]
    assert field["maximum"] == MAX_TOP_K
    assert field["minimum"] == 1
    assert str(MAX_TOP_K) in field["description"]


@pytest.fixture
def client(monkeypatch):
    """The real FastAPI app with only the heavy RAG class replaced by a stub."""
    pytest.importorskip("fastapi")
    pytest.importorskip("httpx")
    from fastapi.testclient import TestClient

    class StubRAG:
        def ask(self, question, top_k=5):
            return {"question": question, "top_k_used": top_k}

    fake = types.ModuleType("app.rag")
    fake.DiffusionNotesRAG = StubRAG
    monkeypatch.setitem(sys.modules, "app.rag", fake)
    monkeypatch.delitem(sys.modules, "app.api", raising=False)
    api = importlib.import_module("app.api")
    yield TestClient(api.app)
    sys.modules.pop("app.api", None)


@pytest.mark.parametrize("k", [1, 5, MAX_TOP_K])
def test_api_passes_in_range_top_k_through_unchanged(client, k):
    r = client.post("/ask", json={"question": "q", "top_k": k})
    assert r.status_code == 200
    assert r.json()["top_k_used"] == k


def test_api_default_top_k_unchanged(client):
    assert client.post("/ask", json={"question": "q"}).json()["top_k_used"] == 5


@pytest.mark.parametrize("k", [0, MAX_TOP_K + 1, 10_000])
def test_api_rejects_out_of_range_top_k_with_422(client, k):
    assert client.post("/ask", json={"question": "q", "top_k": k}).status_code == 422


@pytest.mark.parametrize("value", ["0", str(MAX_TOP_K + 1)])
def test_config_rejects_out_of_range_top_k_env(monkeypatch, value):
    import app.config

    monkeypatch.setenv("TOP_K", value)
    with pytest.raises(ValueError, match="TOP_K"):
        importlib.reload(app.config)
    monkeypatch.delenv("TOP_K")
    importlib.reload(app.config)  # restore a valid module state for other tests


def test_config_accepts_boundary_values(monkeypatch):
    import app.config

    for value in ("1", str(MAX_TOP_K)):
        monkeypatch.setenv("TOP_K", value)
        assert importlib.reload(app.config).TOP_K == int(value)
    monkeypatch.delenv("TOP_K")
    importlib.reload(app.config)
