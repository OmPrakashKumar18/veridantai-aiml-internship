import pytest

from fastapi.testclient import TestClient
from app.main import app


@pytest.fixture
def client():
    with TestClient(app) as test_client:
        yield test_client


def test_skill_gap_success(client):
    response = client.post(
        "/skill-gap",
        json={
            "job_id": "J001",
            "resume_id": "R001"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["job_id"] == "J001"
    assert data["resume_id"] == "R001"
    assert data["matched_skill_count"] == 13
    assert data["missing_skill_count"] == 2
    assert data["skill_coverage_percentage"] == 86.67


def test_unknown_job_id(client):
    response = client.post(
        "/skill-gap",
        json={
            "job_id": "J999",
            "resume_id": "R001"
        }
    )

    assert response.status_code == 404


def test_unknown_resume_id(client):
    response = client.post(
        "/skill-gap",
        json={
            "job_id": "J001",
            "resume_id": "R999"
        }
    )

    assert response.status_code == 404


def test_resume_with_no_matching_skills(client):
    response = client.post(
        "/skill-gap",
        json={
            "job_id": "J005",
            "resume_id": "R010"
        }
    )

    assert response.status_code == 200

    data = response.json()

    assert data["matched_skills"] == []
    assert data["matched_skill_count"] == 0
    assert data["missing_skill_count"] == 19
    assert data["skill_coverage_percentage"] == 0


def test_missing_job_id(client):
    response = client.post(
        "/skill-gap",
        json={
            "resume_id": "R001"
        }
    )

    assert response.status_code == 422


def test_missing_resume_id(client):
    response = client.post(
        "/skill-gap",
        json={
            "job_id": "J001"
        }
    )

    assert response.status_code == 422


def test_empty_job_id(client):
    response = client.post(
        "/skill-gap",
        json={
            "job_id": "",
            "resume_id": "R001"
        }
    )

    assert response.status_code == 422