import sys
import importlib.util
from pathlib import Path

import numpy as np


# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]

DAY8_DIR = BASE_DIR / "day08_semantic_matcher"
DAY9_DIR = BASE_DIR / "day09_skill_gap"


# Import Day 8 matcher
matcher_path = DAY8_DIR / "app" / "matcher.py"

matcher_spec = importlib.util.spec_from_file_location(
    "day08_matcher_module",
    matcher_path
)

matcher_module = importlib.util.module_from_spec(matcher_spec)
matcher_spec.loader.exec_module(matcher_module)

rank_resumes = matcher_module.rank_resumes


# Import Day 9 skill-gap module directly
skill_gap_path = DAY9_DIR / "app" / "skill_gap.py"

spec = importlib.util.spec_from_file_location(
    "day09_skill_gap_module",
    skill_gap_path
)

skill_gap_module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(skill_gap_module)

generate_skill_gap_report = (
    skill_gap_module.generate_skill_gap_report
)


# Normalize hybrid scores between 0 and 1
def normalize_scores(scores):

    scores = np.array(scores, dtype=float)

    min_score = np.min(scores)
    max_score = np.max(scores)

    if max_score == min_score:
        return np.zeros(len(scores))

    normalized = (
        (scores - min_score)
        / (max_score - min_score)
    )

    return normalized


# Generate explanation
def generate_explanation(
    matched_skills,
    missing_skills,
    skill_coverage
):

    if matched_skills:
        matched_text = ", ".join(matched_skills[:5])
    else:
        matched_text = "No required skills matched"

    if missing_skills:
        missing_text = ", ".join(missing_skills[:5])
    else:
        missing_text = "No major required skill gaps"

    reason = (
        f"The resume covers {skill_coverage:.2f}% of the "
        f"required skills. Matched skills include: "
        f"{matched_text}. Missing skills include: "
        f"{missing_text}."
    )

    return reason


# Generate match reports for one job
def generate_ranked_reports(
    job_id,
    top_k=10,
    weight=0.5
):

    if not 1 <= top_k <= 20:
        raise ValueError(
            "top_k must be between 1 and 20."
        )

    if not 0 <= weight <= 1:
        raise ValueError(
            "weight must be between 0 and 1."
        )

    # Get all Day 8 hybrid matching results
    hybrid_results = rank_resumes(
        job_id=job_id,
        method="hybrid",
        top_k=20,
        tfidf_weight=0.5
    )

    results = hybrid_results["results"]

    # Normalize hybrid scores across all resumes for this job
    raw_scores = [
        result["similarity_score"]
        for result in results
    ]

    normalized_scores = normalize_scores(raw_scores)

    reports = []

    for index, result in enumerate(results):

        resume_id = result["resume_id"]

        # Get Day 9 skill-gap information
        skill_report = generate_skill_gap_report(
            job_id=job_id,
            resume_id=resume_id
        )

        skill_coverage = (
            skill_report["skill_coverage_percentage"] / 100
        )

        hybrid_score = float(normalized_scores[index])

        # Calculate combined score
        combined_score = (
            weight * hybrid_score
            + (1 - weight) * skill_coverage
        )

        matched_skills = skill_report["matched_skills"]
        missing_skills = skill_report["missing_skills"]

        reason = generate_explanation(
            matched_skills,
            missing_skills,
            skill_report["skill_coverage_percentage"]
        )

        reports.append({
            "resume_id": resume_id,
            "combined_score": round(combined_score, 4),
            "hybrid_score": round(hybrid_score, 4),
            "skill_coverage_score": round(skill_coverage, 4),
            "skill_coverage_percentage": (
                skill_report["skill_coverage_percentage"]
            ),
            "matched_skills": matched_skills,
            "missing_skills": missing_skills,
            "reason": reason
        })

    # Rank by combined score
    reports.sort(
        key=lambda item: item["combined_score"],
        reverse=True
    )

    # Assign final ranks and select top results
    final_reports = []

    for rank, report in enumerate(
        reports[:top_k],
        start=1
    ):

        report["rank"] = rank
        final_reports.append(report)

    return {
        "job_id": hybrid_results["job_id"],
        "job_title": hybrid_results["job_title"],
        "weight": weight,
        "total_resumes_evaluated": len(results),
        "top_k": top_k,
        "results": final_reports
    }