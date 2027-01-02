import json
import csv
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[2]

sys.path.insert(
    0,
    str(BASE_DIR / "day10_match_report")
)

from app.combined_matcher import generate_ranked_reports


# Evaluation paths
DAY8_DIR = BASE_DIR / "day08_semantic_matcher"

LABELS_FILE = (
    DAY8_DIR / "data" / "relevance_labels.json"
)

OUTPUT_FILE = (
    BASE_DIR / "day10_match_report"
    / "evaluation_results.csv"
)


# Fixed split decided before evaluation
TRAIN_JOBS = ["J001", "J002", "J003"]
TEST_JOBS = ["J004", "J005"]

WEIGHTS = [0.3, 0.5, 0.7]


def load_labels():

    with open(LABELS_FILE, encoding="utf-8") as file:
        data = json.load(file)

    return {
        job["job_id"]: set(job["relevant_resume_ids"])
        for job in data["relevance_labels"]
    }


def precision_at_3(ranked_ids, relevant_ids):

    top_3 = ranked_ids[:3]

    relevant_count = sum(
        resume_id in relevant_ids
        for resume_id in top_3
    )

    return relevant_count / 3


def evaluate_job(job_id, labels, weight):

    result = generate_ranked_reports(
        job_id=job_id,
        top_k=20,
        weight=weight
    )

    reports = result["results"]

    relevant_ids = labels[job_id]

    hybrid_ranked = sorted(
        reports,
        key=lambda x: x["hybrid_score"],
        reverse=True
    )

    coverage_ranked = sorted(
        reports,
        key=lambda x: x["skill_coverage_score"],
        reverse=True
    )

    combined_ranked = sorted(
        reports,
        key=lambda x: x["combined_score"],
        reverse=True
    )

    hybrid_p3 = precision_at_3(
        [x["resume_id"] for x in hybrid_ranked],
        relevant_ids
    )

    coverage_p3 = precision_at_3(
        [x["resume_id"] for x in coverage_ranked],
        relevant_ids
    )

    combined_p3 = precision_at_3(
        [x["resume_id"] for x in combined_ranked],
        relevant_ids
    )

    return {
        "job_id": job_id,
        "hybrid": hybrid_p3,
        "coverage": coverage_p3,
        "combined": combined_p3
    }


def main():

    labels = load_labels()

    print("=" * 65)
    print("DAY 10 - FAIR COMBINED SCORE EVALUATION")
    print("=" * 65)

    # Phase 1: Select best weight using training jobs only
    print("\nPHASE 1: TRAINING / WEIGHT SELECTION")

    weight_results = []

    for weight in WEIGHTS:

        combined_scores = []

        for job_id in TRAIN_JOBS:

            result = evaluate_job(
                job_id,
                labels,
                weight
            )

            combined_scores.append(
                result["combined"]
            )

        average_score = (
            sum(combined_scores) / len(combined_scores)
        )

        weight_results.append({
            "weight": weight,
            "average_precision": average_score
        })

        print(
            f"Weight {weight:.1f} | "
            f"Mean Precision@3: {average_score:.4f}"
        )

    # Select best weight using training results only.
    # If tied, prefer the middle weight (0.5).
    best_result = max(
        weight_results,
        key=lambda x: (
            x["average_precision"],
            -abs(x["weight"] - 0.5)
        )
    )

    best_weight = best_result["weight"]

    print("\nSelected Combined Weight:", best_weight)

    # Phase 2: Independent testing on remaining jobs
    print("\nPHASE 2: FINAL TESTING")

    test_results = []

    for job_id in TEST_JOBS:

        result = evaluate_job(
            job_id,
            labels,
            best_weight
        )

        test_results.append(result)

        print(
            f"\n{job_id} | "
            f"Hybrid: {result['hybrid']:.4f} | "
            f"Skill Coverage: {result['coverage']:.4f} | "
            f"Combined: {result['combined']:.4f}"
        )

    # Save final testing comparison
    with open(
        OUTPUT_FILE,
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = [
            "job_id",
            "hybrid_precision_at_3",
            "skill_coverage_precision_at_3",
            "combined_precision_at_3",
            "selected_weight"
        ]

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()

        for result in test_results:

            writer.writerow({
                "job_id": result["job_id"],
                "hybrid_precision_at_3": result["hybrid"],
                "skill_coverage_precision_at_3": (
                    result["coverage"]
                ),
                "combined_precision_at_3": result["combined"],
                "selected_weight": best_weight
            })

    print("\nEvaluation saved:", OUTPUT_FILE)
    print("\nEvaluation completed successfully!")


if __name__ == "__main__":
    main()