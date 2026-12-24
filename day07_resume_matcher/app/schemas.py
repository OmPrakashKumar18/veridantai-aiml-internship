"""
Day 7 - Resume Matching API Schemas

Defines request and response validation models
for the resume-to-job matching API.
"""

from pydantic import BaseModel, Field, ConfigDict


# --------------------------------------------------
# 1. Match Request Schema
# --------------------------------------------------

class ResumeMatchRequest(BaseModel):

    model_config = ConfigDict(extra="forbid")

    job_id: str = Field(
        ...,
        pattern=r"^J\d{3}$",
        description="Job ID to match against resumes",
        examples=["J001"]
    )


# --------------------------------------------------
# 2. Individual Resume Match Schema
# --------------------------------------------------

class ResumeMatchItem(BaseModel):

    rank: int = Field(
        ...,
        ge=1,
        description="Resume ranking position"
    )

    resume_id: str = Field(
        ...,
        description="Unique fictional resume identifier"
    )

    similarity_score: float = Field(
        ...,
        ge=0.0,
        le=1.0,
        description="Cosine similarity score"
    )

    matched_keywords: list[str] = Field(
        ...,
        description="Keywords matched between resume and job"
    )


# --------------------------------------------------
# 3. Complete Match Response Schema
# --------------------------------------------------

class ResumeMatchResponse(BaseModel):

    job_id: str

    job_title: str

    total_resumes_evaluated: int

    total_matches_returned: int

    ranked_resumes: list[ResumeMatchItem]