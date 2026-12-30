import pytest

from app.matcher import rank_resumes
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_tfidf_matching():
    result = rank_resumes("J001", method="tfidf", top_k=3)

    assert result["method"] == "tfidf"
    assert result["job_id"] == "J001"
    assert len(result["results"]) == 3


def test_embedding_matching():
    result = rank_resumes("J001", method="embedding", top_k=3)

    assert result["method"] == "embedding"
    assert len(result["results"]) == 3


def test_hybrid_matching():
    result = rank_resumes(
        "J001",
        method="hybrid",
        top_k=3,
        tfidf_weight=0.5
    )

    assert result["method"] == "hybrid"
    assert len(result["results"]) == 3


def test_invalid_method():
    with pytest.raises(ValueError):
        rank_resumes("J001", method="invalid")


def test_invalid_job_id():
    with pytest.raises(KeyError):
        rank_resumes("J999", method="tfidf")


def test_invalid_top_k():
    with pytest.raises(ValueError):
        rank_resumes("J001", method="tfidf", top_k=0)


def test_match_api_success(client):
    response = client.post(
        "/match",
        json={
            "job_id": "J001",
            "method": "tfidf",
            "top_k": 3
        }
    )

    assert response.status_code == 200
    assert response.json()["job_id"] == "J001"


def test_match_api_invalid_method(client):
    response = client.post(
        "/match",
        json={
            "job_id": "J001",
            "method": "invalid",
            "top_k": 3
        }
    )

    assert response.status_code == 422


def test_match_api_unknown_job(client):
    response = client.post(
        "/match",
        json={
            "job_id": "J999",
            "method": "tfidf",
            "top_k": 3
        }
    )

    assert response.status_code == 404
    assert response.json()["detail"] == "Job ID 'J999' not found."