import json
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

EXTRACTED_FILE = DATA_DIR / "extracted_skills.json"
OUTPUT_FILE = DATA_DIR / "skill_gap_reports.json"


def load_extracted_data():
    """Load extracted resume and job skills."""

    if not EXTRACTED_FILE.exists():
        raise FileNotFoundError(
            "Extracted skills not found. Run extract_dataset first."
        )

    with open(EXTRACTED_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def generate_skill_gap_report(job_id, resume_id):
    """Generate a skill-gap report for one resume-job pair."""

    data = load_extracted_data()

    # Find selected job
    selected_job = next(
        (
            job for job in data["jobs"]
            if job["job_id"] == job_id
        ),
        None
    )

    if selected_job is None:
        raise KeyError(f"Job ID '{job_id}' not found.")

    # Find selected resume
    selected_resume = next(
        (
            resume for resume in data["resumes"]
            if resume["resume_id"] == resume_id
        ),
        None
    )

    if selected_resume is None:
        raise KeyError(f"Resume ID '{resume_id}' not found.")

    # Extract skill sets
    required_skills = selected_job["required_skills"]
    resume_skills = set(selected_resume["skills"])

    # Identify matched and missing skills
    matched_skills = [
        skill
        for skill in required_skills
        if skill in resume_skills
    ]

    missing_skills = [
        skill
        for skill in required_skills
        if skill not in resume_skills
    ]

    # Calculate skill coverage
    total_required = len(required_skills)
    total_matched = len(matched_skills)

    coverage = (
        (total_matched / total_required) * 100
        if total_required > 0
        else 0.0
    )

    return {
        "job_id": job_id,
        "job_title": selected_job["job_title"],
        "resume_id": resume_id,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "required_skill_count": total_required,
        "matched_skill_count": total_matched,
        "missing_skill_count": len(missing_skills),
        "skill_coverage_percentage": round(coverage, 2)
    }


def generate_all_skill_gap_reports():
    """Generate reports for all resume-job combinations."""

    data = load_extracted_data()

    reports = []

    for job in data["jobs"]:

        for resume in data["resumes"]:

            report = generate_skill_gap_report(
                job_id=job["job_id"],
                resume_id=resume["resume_id"]
            )

            reports.append(report)

    result = {
        "total_reports": len(reports),
        "reports": reports
    }

    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, ensure_ascii=False)

    return result


if __name__ == "__main__":

    result = generate_all_skill_gap_reports()

    print("=" * 55)
    print("DAY 9 - SKILL-GAP ANALYSIS")
    print("=" * 55)

    print("Total Skill-Gap Reports:", result["total_reports"])

    print("\nSAMPLE SKILL-GAP REPORT")
    print("-" * 55)

    sample = result["reports"][0]

    print("Job ID:", sample["job_id"])
    print("Job Title:", sample["job_title"])
    print("Resume ID:", sample["resume_id"])

    print("\nMatched Skills:")
    print(", ".join(sample["matched_skills"]))

    print("\nMissing Skills:")
    print(", ".join(sample["missing_skills"]))

    print("\nRequired Skills:", sample["required_skill_count"])
    print("Matched Skills:", sample["matched_skill_count"])
    print("Missing Skills:", sample["missing_skill_count"])

    print(
        "Skill Coverage:",
        str(sample["skill_coverage_percentage"]) + "%"
    )

    print("\n" + "=" * 55)
    print("Skill-Gap Analysis Completed Successfully!")
    print("Output:", OUTPUT_FILE)
    print("=" * 55)