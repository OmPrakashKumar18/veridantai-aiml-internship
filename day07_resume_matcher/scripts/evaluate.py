"""
Day 7 - Resume Matching Evaluation

Evaluates:
1. Precision@3 for all five jobs
2. False positive rankings
3. Relevant resumes ranked outside top 3
4. Overall macro average Precision@3
"""

import json
import sys

from pathlib import Path

# Add project root to Python path
BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from app.matcher import rank_resumes_for_job


# --------------------------------------------------
# 1. Load Manual Relevance Labels
# --------------------------------------------------

LABELS_PATH = BASE_DIR / "data" / "relevance_labels.json"

with LABELS_PATH.open("r", encoding="utf-8") as file:
    label_data = json.load(file)

relevance_labels = label_data["relevance_labels"]


# --------------------------------------------------
# 2. Evaluate All Job Descriptions
# --------------------------------------------------

results = []
ranking_errors = []

print("\nDAY 7 RESUME MATCHING EVALUATION")
print("=" * 65)

for job in relevance_labels:

    job_id = job["job_id"]
    job_title = job["job_title"]

    relevant_ids = set(job["relevant_resume_ids"])

    # Retrieve Top 3 resumes
    top3_result = rank_resumes_for_job(
        job_id,
        top_k=3
    )

    top3 = top3_result["ranked_resumes"]

    top3_ids = {
        resume["resume_id"]
        for resume in top3
    }

    # Calculate Precision@3
    relevant_hits = len(top3_ids.intersection(relevant_ids))

    precision_at_3 = relevant_hits / 3

    results.append(precision_at_3)

    print(f"\nJob: {job_title} ({job_id})")
    print(f"Relevant Matches: {relevant_hits}/3")
    print(f"Precision@3: {precision_at_3:.4f}")

    # Retrieve all 15 resumes for ranking analysis
    full_result = rank_resumes_for_job(job_id)

    full_ranking = full_result["ranked_resumes"]

    rank_lookup = {
        resume["resume_id"]: resume
        for resume in full_ranking
    }

    # Identify false positives in Top 3
    for resume in top3:

        if resume["resume_id"] not in relevant_ids:

            ranking_errors.append({

                "job_id": job_id,
                "job_title": job_title,
                "resume_id": resume["resume_id"],
                "rank": resume["rank"],
                "score": resume["similarity_score"],
                "error_type": "False Positive - Non-relevant resume in Top 3"

            })

    # Identify relevant resumes outside Top 3
    for resume_id in relevant_ids:

        if resume_id not in top3_ids:

            resume = rank_lookup[resume_id]

            ranking_errors.append({

                "job_id": job_id,
                "job_title": job_title,
                "resume_id": resume_id,
                "rank": resume["rank"],
                "score": resume["similarity_score"],
                "error_type": "False Negative - Relevant resume ranked outside Top 3"

            })


# --------------------------------------------------
# 3. Overall Precision@3
# --------------------------------------------------

macro_average = sum(results) / len(results)

print("\n" + "=" * 65)
print("OVERALL EVALUATION SUMMARY")
print("=" * 65)

print(f"Total Jobs Evaluated: {len(results)}")

print(f"Macro Average Precision@3: {macro_average:.4f}")

print(f"Macro Average Percentage: {macro_average * 100:.2f}%")


# --------------------------------------------------
# 4. Ranking Error Analysis
# --------------------------------------------------

print("\nRANKING ERROR ANALYSIS")
print("=" * 65)

if not ranking_errors:

    print("No ranking errors identified.")

else:

    for index, error in enumerate(ranking_errors, start=1):

        print(f"\nError {index}")
        print("Job:", error["job_title"])
        print("Resume:", error["resume_id"])
        print("Rank:", error["rank"])
        print("Similarity Score:", error["score"])
        print("Error Type:", error["error_type"])