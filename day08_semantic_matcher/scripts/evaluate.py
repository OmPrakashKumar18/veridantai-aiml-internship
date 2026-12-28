import json
import csv
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(BASE_DIR))

from app.matcher import rank_resumes


BASE_DIR = Path(__file__).resolve().parents[1]

LABELS_FILE = BASE_DIR / "data" / "relevance_labels.json"
OUTPUT_FILE = BASE_DIR / "evaluation_results.csv"


def load_relevance_labels():
    with open(LABELS_FILE, "r", encoding="utf-8") as file:
        data = json.load(file)

    return data["relevance_labels"]


def calculate_precision_at_3(ranked_resume_ids, relevant_resume_ids):
    top_3 = ranked_resume_ids[:3]

    relevant_count = sum(
        1 for resume_id in top_3
        if resume_id in relevant_resume_ids
    )

    return relevant_count / 3


def evaluate_all_methods():

    labels = load_relevance_labels()

    evaluation_results = []

    methods = [
        ("tfidf", None),
        ("embedding", None),
        ("hybrid", 0.3),
        ("hybrid", 0.5),
        ("hybrid", 0.7)
    ]

    for job in labels:

        job_id = job["job_id"]
        job_title = job["job_title"]

        relevant_ids = set(job["relevant_resume_ids"])

        print(f"\nEvaluating: {job_title} ({job_id})")

        for method, weight in methods:

            result = rank_resumes(
                job_id=job_id,
                method=method,
                top_k=3,
                tfidf_weight=weight if weight is not None else 0.5
            )

            ranked_ids = [
                resume["resume_id"]
                for resume in result["results"]
            ]

            precision = calculate_precision_at_3(
                ranked_ids,
                relevant_ids
            )

            evaluation_results.append({
                "job_id": job_id,
                "job_title": job_title,
                "method": method,
                "tfidf_weight": weight if weight is not None else "N/A",
                "precision_at_3": round(precision, 4),
                "top_3_resumes": ", ".join(ranked_ids)
            })

            print(
                f"{method.upper()} | "
                f"Weight: {weight} | "
                f"Precision@3: {precision:.4f} | "
                f"Top 3: {ranked_ids}"
            )

    return evaluation_results


def save_results(results):

    fieldnames = [
        "job_id",
        "job_title",
        "method",
        "tfidf_weight",
        "precision_at_3",
        "top_3_resumes"
    ]

    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(results)

    print(f"\nEvaluation results saved to: {OUTPUT_FILE}")


def main():

    print("=" * 65)
    print("RESUME MATCHING MODEL EVALUATION")
    print("=" * 65)

    results = evaluate_all_methods()

    save_results(results)

    print("\nEvaluation completed successfully!")
    print(f"Total evaluation records: {len(results)}")


if __name__ == "__main__":
    main()