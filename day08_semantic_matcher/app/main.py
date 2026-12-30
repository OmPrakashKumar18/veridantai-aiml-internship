from typing import Literal

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.matcher import rank_resumes, initialize_resources

from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    initialize_resources()
    yield
app = FastAPI(
    title="Smart Resume Matching API",
    description="Resume matching using TF-IDF, Sentence Embeddings and Hybrid Scoring.",
    version="1.0.0",
    lifespan=lifespan
)

class MatchRequest(BaseModel):
    job_id: str
    method: Literal["tfidf", "embedding", "hybrid"] = "tfidf"
    top_k: int = Field(default=3, ge=1, le=20)
    tfidf_weight: float = Field(default=0.5, ge=0, le=1)


@app.get("/")
def home():
    return {
        "message": "Smart Resume Matching API is running!",
        "available_methods": [
            "tfidf",
            "embedding",
            "hybrid"
        ]
    }


@app.post("/match")
def match_resumes(request: MatchRequest):

    try:
        result = rank_resumes(
            job_id=request.job_id,
            method=request.method,
            top_k=request.top_k,
            tfidf_weight=request.tfidf_weight
        )

        return result

    except KeyError as error:
        raise HTTPException(
            status_code=404,
            detail=error.args[0]
    )

    except ValueError as error:
        raise HTTPException(
            status_code=400,
            detail=str(error)
        )