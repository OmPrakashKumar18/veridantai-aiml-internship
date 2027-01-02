import sys
from pathlib import Path

from fastapi.testclient import TestClient


# Add Day 10 directory to Python path
BASE_DIR = Path(__file__).resolve().parents[2]
DAY10_DIR = BASE_DIR / "day10_match_report"

sys.path.insert(0, str(DAY10_DIR))

from app.main import app
from app import main


client = TestClient(app)


# Test 1: Health endpoint
def test_health_endpoint():

    response = client.get("/health")

    assert response.status_code == 200
    assert response.json()["status"] == "healthy"


# Test 2: Successful match report
def test_successful_match_report(monkeypatch):

    mock_result = {
        "job_id": "J001",
        "job_title": "Python Developer",
        "weight": 0.5,
        "total_resumes_evaluated": 20,
        "results": [
            {
                "resume_id": "R001",
                "combined_score": 0.93,
                "hybrid_score": 1.0,
                "skill_coverage_score": 0.86,
                "skill_coverage_percentage": 86.0,
                "matched_skills": ["Python", "SQL"],
                "missing_skills": ["Docker"],
                "reason": "Strong Python and SQL match.",
                "rank": 1
            }
        ]
    }

    monkeypatch.setattr(
        main,
        "generate_ranked_reports",
        lambda **kwargs: mock_result
    )

    response = client.post(
        "/match-report",
        json={"job_id": "J001", "top_k": 1}
    )

    assert response.status_code == 200
    assert response.json()["success"] is True
    assert response.json()["results"][0]["resume_id"] == "R001"


# Test 3: Unknown job ID
def test_unknown_job_id(monkeypatch):

    def mock_error(**kwargs):
        raise KeyError("Job ID 'J999' not found.")

    monkeypatch.setattr(
        main,
        "generate_ranked_reports",
        mock_error
    )

    response = client.post(
        "/match-report",
        json={"job_id": "J999", "top_k": 3}
    )

    assert response.status_code == 404


# Test 4: Invalid top_k
def test_invalid_top_k():

    response = client.post(
        "/match-report",
        json={"job_id": "J001", "top_k": 0}
    )

    assert response.status_code == 422


# Test 5: Correct ranking order
def test_correct_ranking_order(monkeypatch):

    mock_result = {
        "job_id": "J001",
        "job_title": "Python Developer",
        "weight": 0.5,
        "total_resumes_evaluated": 20,
        "results": [
            {
                "resume_id": "R001",
                "combined_score": 0.93,
                "rank": 1
            },
            {
                "resume_id": "R011",
                "combined_score": 0.75,
                "rank": 2
            },
            {
                "resume_id": "R003",
                "combined_score": 0.62,
                "rank": 3
            }
        ]
    }

    monkeypatch.setattr(
        main,
        "generate_ranked_reports",
        lambda **kwargs: mock_result
    )

    response = client.post(
        "/match-report",
        json={"job_id": "J001", "top_k": 3}
    )

    results = response.json()["results"]

    scores = [
        item["combined_score"]
        for item in results
    ]

    assert response.status_code == 200
    assert scores == sorted(scores, reverse=True)


# Test 6: Match explanation and skill details
def test_match_report_contains_explanation_and_skills(monkeypatch):

    mock_result = {
        "job_id": "J001",
        "job_title": "Python Developer",
        "weight": 0.5,
        "total_resumes_evaluated": 20,
        "results": [
            {
                "resume_id": "R001",
                "combined_score": 0.93,
                "hybrid_score": 1.0,
                "skill_coverage_score": 0.86,
                "skill_coverage_percentage": 86.0,
                "matched_skills": ["Python", "SQL"],
                "missing_skills": ["Docker"],
                "reason": "Strong Python and SQL match.",
                "rank": 1
            }
        ]
    }

    monkeypatch.setattr(
        main,
        "generate_ranked_reports",
        lambda **kwargs: mock_result
    )

    response = client.post(
        "/match-report",
        json={"job_id": "J001", "top_k": 1}
    )

    report = response.json()["results"][0]

    assert "combined_score" in report
    assert "hybrid_score" in report
    assert "skill_coverage_score" in report
    assert "matched_skills" in report
    assert "missing_skills" in report
    assert "reason" in report