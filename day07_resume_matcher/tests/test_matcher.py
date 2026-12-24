"""
Day 7 - Resume Matching System
Pytest Test Suite

Tests:
1. Dataset loading
2. Top 3 resume ranking
3. Similarity score ordering
4. Similarity score validation
5. Invalid job ID handling
6. Invalid top_k handling
"""

import pytest

from app.matcher import (
    load_datasets,
    rank_resumes_for_job
)


# --------------------------------------------------
# Test 1 - Dataset Loading
# --------------------------------------------------

def test_dataset_loading():

    resumes, jobs = load_datasets()

    assert len(resumes) == 15
    assert len(jobs) == 5


# --------------------------------------------------
# Test 2 - Top 3 Resume Ranking
# --------------------------------------------------

def test_top_three_resume_ranking():

    result = rank_resumes_for_job(
        "J001",
        top_k=3
    )

    assert len(result["ranked_resumes"]) == 3

    assert result["job_id"] == "J001"


# --------------------------------------------------
# Test 3 - Similarity Score Ordering
# --------------------------------------------------

def test_similarity_scores_are_descending():

    result = rank_resumes_for_job(
        "J001",
        top_k=3
    )

    scores = [
        resume["similarity_score"]
        for resume in result["ranked_resumes"]
    ]

    assert scores == sorted(
        scores,
        reverse=True
    )


# --------------------------------------------------
# Test 4 - Similarity Score Validation
# --------------------------------------------------

def test_similarity_scores_are_valid():

    result = rank_resumes_for_job(
        "J002",
        top_k=3
    )

    for resume in result["ranked_resumes"]:

        assert 0.0 <= resume["similarity_score"] <= 1.0


# --------------------------------------------------
# Test 5 - Invalid Job ID
# --------------------------------------------------

def test_invalid_job_id():

    with pytest.raises(ValueError):

        rank_resumes_for_job(
            "J999",
            top_k=3
        )


# --------------------------------------------------
# Test 6 - Invalid Top K
# --------------------------------------------------

def test_invalid_top_k():

    with pytest.raises(ValueError):

        rank_resumes_for_job(
            "J001",
            top_k=0
        )