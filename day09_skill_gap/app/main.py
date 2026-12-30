from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

from app.skill_gap import generate_skill_gap_report


# FastAPI application
app = FastAPI(
    title="Skill Extraction & Skill-Gap API",
    description=(
        "API for identifying matched skills, missing skills "
        "and skill coverage between resumes and job descriptions."
    ),
    version="1.0.0"
)


# Request schema
class SkillGapRequest(BaseModel):

    job_id: str = Field(min_length=1)
    resume_id: str = Field(min_length=1)


# Home endpoint
@app.get("/")
def home():

    return {
        "message": "Skill-Gap API is running!",
        "endpoint": "POST /skill-gap"
    }


# Skill-gap endpoint
@app.post("/skill-gap")
def skill_gap(request: SkillGapRequest):

    try:

        result = generate_skill_gap_report(
            job_id=request.job_id,
            resume_id=request.resume_id
        )

        return result

    except KeyError as error:

        raise HTTPException(
            status_code=404,
            detail=error.args[0]
        )