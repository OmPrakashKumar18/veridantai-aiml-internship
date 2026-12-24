"""
Day 7 - FastAPI Endpoint Tests

Tests the Resume Matching API endpoints.
"""

from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


# Test 1: API Health Check
def test_home_endpoint():

    response = client.get("/")

    assert response.status_code == 200

    data = response.json()

    assert data["model"] == "TF-IDF + Cosine Similarity"


# Test 2: Successful Resume Matching
def test_successful_resume_matching():

    response = client.post(
        "/match",
        json={"job_id": "J001"}
    )

    assert response.status_code == 200

    data = response.json()

    assert data["job_id"] == "J001"

    assert len(data["ranked_resumes"]) == 3

    assert data["total_resumes_evaluated"] == 15


# Test 3: Invalid Job ID
def test_invalid_job_id():

    response = client.post(
        "/match",
        json={"job_id": "J999"}
    )

    assert response.status_code == 404


# Test 4: Invalid Job ID Format
def test_invalid_job_id_format():

    response = client.post(
        "/match",
        json={"job_id": "INVALID"}
    )

    assert response.status_code == 422


# Test 5: Missing Job ID
def test_missing_job_id():

    response = client.post(
        "/match",
        json={}
    )

    assert response.status_code == 422