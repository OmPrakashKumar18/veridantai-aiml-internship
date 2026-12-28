"""
Day 7 - Resume to Job Matching System

Implements:
1. Text cleaning
2. TF-IDF vectorization
3. Cosine similarity
4. Resume ranking
5. Matched keyword extraction
"""

import json
import re
import unicodedata

from pathlib import Path
from typing import Any

import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# --------------------------------------------------
# 1. Project Configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_DIR = BASE_DIR / "data"

RESUMES_PATH = DATA_DIR / "resumes.json"

JOBS_PATH = DATA_DIR / "job_descriptions.json"


# --------------------------------------------------
# 2. Load JSON Data
# --------------------------------------------------

def load_json_file(file_path: Path) -> dict:

    if not file_path.exists():
        raise FileNotFoundError(
            f"Data file not found: {file_path}"
        )

    with file_path.open("r", encoding="utf-8") as file:
        return json.load(file)


def load_datasets() -> tuple[list[dict], list[dict]]:

    resume_data = load_json_file(RESUMES_PATH)

    job_data = load_json_file(JOBS_PATH)

    resumes = resume_data.get("resumes", [])

    jobs = job_data.get("job_descriptions", [])

    if not resumes:
        raise ValueError("Resume dataset is empty.")

    if not jobs:
        raise ValueError("Job description dataset is empty.")

    return resumes, jobs


# --------------------------------------------------
# 3. Text Cleaning
# --------------------------------------------------

def clean_text(text: str) -> str:

    if not isinstance(text, str):
        raise TypeError("Input text must be a string.")

    text = unicodedata.normalize("NFKD", text)

    text = text.encode(
        "ascii",
        "ignore"
    ).decode("utf-8")

    text = text.lower()

    text = re.sub(
        r"[^a-z0-9+#./-]+",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


# --------------------------------------------------
# 4. Build TF-IDF Vectors
# --------------------------------------------------

def build_tfidf_vectors(
    resumes: list[dict],
    jobs: list[dict]
):

    resume_texts = [
        clean_text(resume["resume_text"])
        for resume in resumes
    ]

    job_texts = [
        clean_text(job["description"])
        for job in jobs
    ]

    # Combine documents into a single corpus
    corpus = resume_texts + job_texts

    vectorizer = TfidfVectorizer(
    ngram_range=(1, 2),
    min_df=1,
    lowercase=True,
    stop_words="english",
    sublinear_tf=True
    )

    tfidf_matrix = vectorizer.fit_transform(corpus)

    resume_matrix = tfidf_matrix[:len(resumes)]

    job_matrix = tfidf_matrix[len(resumes):]

    return (
        vectorizer,
        resume_matrix,
        job_matrix
    )


# --------------------------------------------------
# 5. Extract Matched Keywords
# --------------------------------------------------

def extract_matched_keywords(
    job_vector,
    resume_vector,
    feature_names: np.ndarray,
    limit: int = 8
) -> list[str]:

    common_terms = job_vector.multiply(
        resume_vector
    ).tocoo()

    if common_terms.nnz == 0:
        return []

    ranked_terms = sorted(
        zip(
            common_terms.col,
            common_terms.data
        ),
        key=lambda item: item[1],
        reverse=True
    )

    keywords = [
        str(feature_names[index])
        for index, _ in ranked_terms[:limit]
    ]

    return keywords


# --------------------------------------------------
# 6. Rank Resumes for a Job
# --------------------------------------------------

def rank_resumes_for_job(
    job_id: str,
    top_k: int | None = None
) -> dict[str, Any]:

    resumes, jobs = load_datasets()

    # Find requested job description
    selected_job = next(
        (
            job for job in jobs
            if job["job_id"] == job_id
        ),
        None
    )

    if selected_job is None:
        raise ValueError(
            f"Job ID not found: {job_id}"
        )

    # Build TF-IDF vectors
    vectorizer, resume_matrix, job_matrix = (
        build_tfidf_vectors(resumes, jobs)
    )

    job_index = jobs.index(selected_job)

    job_vector = job_matrix[job_index]

    # Calculate cosine similarity
    similarity_scores = cosine_similarity(
        job_vector,
        resume_matrix
    ).flatten()

    # Rank resumes from highest to lowest score
    ranked_indices = np.argsort(
        -similarity_scores,
        kind="stable"
    )

    if top_k is not None:

        if top_k <= 0:
            raise ValueError(
                "top_k must be greater than zero."
            )

        ranked_indices = ranked_indices[:top_k]

    feature_names = vectorizer.get_feature_names_out()

    ranked_resumes = []

    for rank, index in enumerate(ranked_indices, start=1):

        resume = resumes[int(index)]

        resume_vector = resume_matrix[int(index)]

        matched_keywords = extract_matched_keywords(
            job_vector,
            resume_vector,
            feature_names
        )

        ranked_resumes.append({

            "rank": rank,

            "resume_id": resume["resume_id"],

            "similarity_score": round(
                float(similarity_scores[index]),
                6
            ),

            "matched_keywords": matched_keywords

        })

    return {

        "job_id": selected_job["job_id"],

        "job_title": selected_job["job_title"],

        "total_resumes_evaluated": len(resumes),

        "total_matches_returned": len(ranked_resumes),

        "ranked_resumes": ranked_resumes

    }