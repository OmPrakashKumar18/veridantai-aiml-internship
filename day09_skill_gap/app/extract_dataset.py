import json
from pathlib import Path

from app.skill_extractor import extract_skills


# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

RESUMES_FILE = DATA_DIR / "resumes.json"
JOBS_FILE = DATA_DIR / "job_descriptions.json"
OUTPUT_FILE = DATA_DIR / "extracted_skills.json"


def load_json(file_path):
    """Load a JSON file."""
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def extract_dataset_skills():
    """Extract skills from all resumes and job descriptions."""

    resumes_data = load_json(RESUMES_FILE)
    jobs_data = load_json(JOBS_FILE)

    resumes = resumes_data["resumes"]
    jobs = jobs_data["job_descriptions"]

    extracted_resumes = []

    # Extract skills from all resumes
    for resume in resumes:

        skills = extract_skills(
            resume["resume_text"]
        )

        extracted_resumes.append({
            "resume_id": resume["resume_id"],
            "skills": skills,
            "skill_count": len(skills)
        })

    extracted_jobs = []

    # Extract required skills from all job descriptions
    for job in jobs:

        skills = extract_skills(
            job["description"]
        )

        extracted_jobs.append({
            "job_id": job["job_id"],
            "job_title": job["job_title"],
            "required_skills": skills,
            "required_skill_count": len(skills)
        })

    # Final extraction report
    result = {
        "total_resumes": len(extracted_resumes),
        "total_jobs": len(extracted_jobs),
        "resumes": extracted_resumes,
        "jobs": extracted_jobs
    }

    # Save extracted skills
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, ensure_ascii=False)

    return result


if __name__ == "__main__":

    result = extract_dataset_skills()

    print("=" * 55)
    print("DAY 9 - BATCH SKILL EXTRACTION")
    print("=" * 55)

    print("\nTotal Resumes:", result["total_resumes"])
    print("Total Jobs:", result["total_jobs"])

    print("\nRESUME SKILL EXTRACTION")
    print("-" * 55)

    for resume in result["resumes"]:
        print(
            f'{resume["resume_id"]}: '
            f'{resume["skill_count"]} skills'
        )
        print("Skills:", ", ".join(resume["skills"]))

    print("\nJOB SKILL EXTRACTION")
    print("-" * 55)

    for job in result["jobs"]:
        print(
            f'{job["job_id"]} - {job["job_title"]}: '
            f'{job["required_skill_count"]} required skills'
        )
        print("Skills:", ", ".join(job["required_skills"]))

    print("\n" + "=" * 55)
    print("Extraction completed successfully!")
    print("Output:", OUTPUT_FILE)
    print("=" * 55)