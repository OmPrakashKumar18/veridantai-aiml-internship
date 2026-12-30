import json
from pathlib import Path


# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"

MANUAL_FILE = DATA_DIR / "manual_labels.json"
EXTRACTED_FILE = DATA_DIR / "extracted_skills.json"
OUTPUT_FILE = DATA_DIR / "evaluation_report.json"


def load_json(file_path):
    with open(file_path, "r", encoding="utf-8") as file:
        return json.load(file)


def calculate_metrics(tp, fp, fn):

    precision = (
        tp / (tp + fp)
        if (tp + fp) > 0 else 0.0
    )

    recall = (
        tp / (tp + fn)
        if (tp + fn) > 0 else 0.0
    )

    f1_score = (
        2 * precision * recall / (precision + recall)
        if (precision + recall) > 0 else 0.0
    )

    return {
        "precision": round(precision * 100, 2),
        "recall": round(recall * 100, 2),
        "f1_score": round(f1_score * 100, 2)
    }


def evaluate_extraction():

    manual_data = load_json(MANUAL_FILE)
    extracted_data = load_json(EXTRACTED_FILE)

    # Create lookup dictionaries
    manual_map = {
        item["resume_id"]: set(item["skills"])
        for item in manual_data["labels"]
    }

    extracted_map = {
        item["resume_id"]: set(item["skills"])
        for item in extracted_data["resumes"]
    }

    # Evaluate only manually labelled resumes
    resume_ids = list(manual_map.keys())

    if len(resume_ids) != 10:
        raise ValueError(
            "Expected exactly 10 manually labelled resumes."
        )

    missing_ids = set(resume_ids) - set(extracted_map)

    if missing_ids:
        raise ValueError(
            f"Missing extracted resumes: {sorted(missing_ids)}"
        )

    total_tp = 0
    total_fp = 0
    total_fn = 0

    per_resume_results = []

    for resume_id in resume_ids:

        actual = manual_map[resume_id]
        predicted = extracted_map[resume_id]

        true_positives = actual & predicted
        false_positives = predicted - actual
        false_negatives = actual - predicted

        tp = len(true_positives)
        fp = len(false_positives)
        fn = len(false_negatives)

        total_tp += tp
        total_fp += fp
        total_fn += fn

        metrics = calculate_metrics(tp, fp, fn)

        per_resume_results.append({
            "resume_id": resume_id,
            "true_positives": tp,
            "false_positives": fp,
            "false_negatives": fn,
            "precision": metrics["precision"],
            "recall": metrics["recall"],
            "f1_score": metrics["f1_score"],
            "false_positive_skills": sorted(false_positives),
            "false_negative_skills": sorted(false_negatives)
        })

    # Overall micro-averaged evaluation
    overall_metrics = calculate_metrics(
        total_tp,
        total_fp,
        total_fn
    )

    result = {
        "evaluation_type": "Micro-average",
        "evaluated_resumes": len(resume_ids),
        "total_manual_labels": sum(
            len(skills) for skills in manual_map.values()
        ),
        "total_predictions": sum(
            len(extracted_map[rid]) for rid in resume_ids
        ),
        "true_positives": total_tp,
        "false_positives": total_fp,
        "false_negatives": total_fn,
        **overall_metrics,
        "per_resume_results": per_resume_results
    }

    # Save evaluation report
    with open(OUTPUT_FILE, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4, ensure_ascii=False)

    return result


if __name__ == "__main__":

    result = evaluate_extraction()

    print("=" * 55)
    print("DAY 9 - EXTRACTION EVALUATION")
    print("=" * 55)

    print("Evaluation Type:", result["evaluation_type"])
    print("Evaluated Resumes:", result["evaluated_resumes"])

    print("\nCONFUSION COUNTS")
    print("-" * 55)

    print("True Positives (TP):", result["true_positives"])
    print("False Positives (FP):", result["false_positives"])
    print("False Negatives (FN):", result["false_negatives"])

    print("\nEVALUATION METRICS")
    print("-" * 55)

    print("Precision:", str(result["precision"]) + "%")
    print("Recall:", str(result["recall"]) + "%")
    print("F1-Score:", str(result["f1_score"]) + "%")

    print("\nPER-RESUME RESULTS")
    print("-" * 55)

    for item in result["per_resume_results"]:

        print(
            item["resume_id"],
            "| TP:", item["true_positives"],
            "| FP:", item["false_positives"],
            "| FN:", item["false_negatives"]
        )

    print("\n" + "=" * 55)
    print("Evaluation Completed Successfully!")
    print("Output:", OUTPUT_FILE)
    print("=" * 55)