"""
Day 7 - Resume to Job Matching API

FastAPI application using TF-IDF vectorization
and Cosine Similarity for resume ranking.
"""

from fastapi import FastAPI, HTTPException

from app.matcher import rank_resumes_for_job

from app.schemas import (
    ResumeMatchRequest,
    ResumeMatchResponse
)


# --------------------------------------------------
# 1. Initialize FastAPI Application
# --------------------------------------------------

app = FastAPI(
    title="Resume to Job Matching API",
    description=(
        "An NLP-based resume matching API using "
        "TF-IDF and Cosine Similarity."
    ),
    version="1.0.0"
)


# --------------------------------------------------
# 2. Root Endpoint
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "Resume to Job Matching API is running.",
        "model": "TF-IDF + Cosine Similarity",
        "version": "1.0.0",
        "available_endpoint": "POST /match"
    }


# --------------------------------------------------
# 3. Resume Matching Endpoint
# --------------------------------------------------

@app.post(
    "/match",
    response_model=ResumeMatchResponse
)
def match_resumes(request: ResumeMatchRequest):

    try:

        result = rank_resumes_for_job(
            job_id=request.job_id,
            top_k=3
        )

        return result

    except ValueError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except FileNotFoundError as error:

        raise HTTPException(
            status_code=500,
            detail="Required dataset file is missing."
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred during resume matching."
        ) from error