import sys
from pathlib import Path

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]

DAY10_DIR = BASE_DIR / "day10_match_report"

sys.path.insert(0, str(DAY10_DIR))

from app.combined_matcher import generate_ranked_reports


# Initialize FastAPI
app = FastAPI(
    title="Day 10 - Explainable Match Report API",
    description=(
        "API for generating explainable resume-job match reports "
        "using hybrid similarity and skill coverage."
    ),
    version="1.0.0"
)


# Request schema
class MatchReportRequest(BaseModel):

    job_id: str = Field(
        ...,
        description="Job ID such as J001 or J002."
    )

    top_k: int = Field(
        default=5,
        ge=1,
        le=10,
        description="Number of ranked reports to return (1-10)."
    )


# Health check
@app.get("/health")
def health_check():

    return {
        "status": "healthy",
        "message": "Match Report API is running."
    }


# Generate explainable match reports
@app.post("/match-report")
def match_report(request: MatchReportRequest):

    try:

        result = generate_ranked_reports(
            job_id=request.job_id,
            top_k=request.top_k,
            weight=0.5
        )

        return {
            "success": True,
            "job_id": result["job_id"],
            "job_title": result["job_title"],
            "selected_weight": result["weight"],
            "total_resumes_evaluated": (
                result["total_resumes_evaluated"]
            ),
            "results": result["results"]
        }

    except KeyError as error:

        raise HTTPException(
            status_code=404,
            detail=str(error).strip("'")
        )

    except ValueError as error:

        raise HTTPException(
            status_code=400,
            detail=str(error)
        )

    except Exception as error:

        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred."
    )