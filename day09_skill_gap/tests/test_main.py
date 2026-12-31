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

def test_c_language_detection():
    from app.skill_extractor import extract_skills

    assert "C" in extract_skills("Programming language: C")


def test_cpp_language_detection():
    from app.skill_extractor import extract_skills

    assert "C++" in extract_skills("Experienced in C++ programming")


def test_csharp_language_detection():
    from app.skill_extractor import extract_skills

    assert "C#" in extract_skills("Experienced in C# development")


def test_r_language_detection():
    from app.skill_extractor import extract_skills

    assert "R" in extract_skills("Programming languages: Python and R")


def test_go_language_detection():
    from app.skill_extractor import extract_skills

    assert "Go" in extract_skills("Proficient in Go programming")
    
def test_language_detection_avoids_false_positives():
    from app.skill_extractor import extract_skills

    text = (
        "I can go to the office. "
        "I received grade C. "
        "The letter R appears in this sentence."
    )

    detected = extract_skills(text)

    assert "Go" not in detected
    assert "C" not in detected
    assert "R" not in detected