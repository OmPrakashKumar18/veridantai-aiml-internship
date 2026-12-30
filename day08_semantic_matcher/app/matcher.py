import json
import re
from pathlib import Path
from functools import lru_cache

import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sentence_transformers import SentenceTransformer


# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data"


# Load JSON datasets
def load_datasets():
    with open(DATA_DIR / "resumes.json", "r", encoding="utf-8") as file:
        resumes = json.load(file)["resumes"]

    with open(DATA_DIR / "job_descriptions.json", "r", encoding="utf-8") as file:
        jobs = json.load(file)["job_descriptions"]

    return resumes, jobs


# Text preprocessing
def clean_text(text):
    text = text.lower()
    text = re.sub(r"[^a-z0-9+#.\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# Load the embedding model only once
@lru_cache(maxsize=1)
def get_embedding_model():
    return SentenceTransformer("all-MiniLM-L6-v2")


# TF-IDF matching
def calculate_tfidf_scores(job_description, resume_texts):
    cleaned_resumes = [clean_text(text) for text in resume_texts]
    cleaned_job = clean_text(job_description)

    corpus = cleaned_resumes + [cleaned_job]

    vectorizer = TfidfVectorizer(
        ngram_range=(1, 2),
        min_df=1,
        lowercase=True,
        stop_words="english",
        sublinear_tf=True
    )

    vectors = vectorizer.fit_transform(corpus)

    resume_vectors = vectors[:-1]
    job_vector = vectors[-1]

    scores = cosine_similarity(job_vector, resume_vectors)[0]

    feature_names = vectorizer.get_feature_names_out()
    job_features = set(
        feature_names[job_vector.toarray()[0] > 0]
    )

    matched_keywords = []

    for resume_vector in resume_vectors:
        resume_features = set(
            feature_names[resume_vector.toarray()[0] > 0]
        )
        matched_keywords.append(
            sorted(job_features.intersection(resume_features))[:10]
        )

    return scores, matched_keywords


# Sentence embedding matching
@lru_cache(maxsize=1)
def get_resume_embeddings():
    resumes, _ = load_datasets()

    resume_texts = [
        resume["resume_text"] for resume in resumes
    ]

    model = get_embedding_model()

    resume_embeddings = model.encode(
        resume_texts,
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    return resume_embeddings


def initialize_resources():
    """Encode all resumes once during application startup."""
    get_resume_embeddings()


def calculate_embedding_scores(job_description):
    model = get_embedding_model()

    resume_embeddings = get_resume_embeddings()

    job_embedding = model.encode(
        [job_description],
        convert_to_numpy=True,
        normalize_embeddings=True
    )

    scores = np.dot(resume_embeddings, job_embedding[0])

    return scores


# Main matching function
def rank_resumes(
    job_id,
    method="tfidf",
    top_k=3,
    tfidf_weight=0.5
):
    if method not in {"tfidf", "embedding", "hybrid"}:
        raise ValueError(
            "Invalid method. Choose tfidf, embedding, or hybrid."
        )

    if not 0 <= tfidf_weight <= 1:
        raise ValueError("tfidf_weight must be between 0 and 1.")

    if top_k < 1:
        raise ValueError("top_k must be at least 1.")

    resumes, jobs = load_datasets()

    selected_job = next(
        (job for job in jobs if job["job_id"] == job_id),
        None
    )

    if selected_job is None:
        raise KeyError(f"Job ID '{job_id}' not found.")

    job_description = selected_job["description"]

    resume_texts = [
        resume["resume_text"] for resume in resumes
    ]

    tfidf_scores = None
    matched_keywords = [[] for _ in resumes]

    if method in {"tfidf", "hybrid"}:
        tfidf_scores, matched_keywords = calculate_tfidf_scores(
            job_description,
            resume_texts
        )

    if method == "tfidf":
        final_scores = tfidf_scores

    elif method == "embedding":
        final_scores = calculate_embedding_scores(job_description)

    else:
        embedding_scores = calculate_embedding_scores(job_description)

        final_scores = (
            tfidf_weight * tfidf_scores
            + (1 - tfidf_weight) * embedding_scores
        )

    ranked_indices = np.argsort(-final_scores, kind="stable")[:top_k]

    results = []

    for rank, index in enumerate(ranked_indices, start=1):
        results.append({
            "rank": rank,
            "resume_id": resumes[index]["resume_id"],
            "similarity_score": round(float(final_scores[index]), 4),
            "matched_keywords": matched_keywords[index]
        })

    return {
        "job_id": selected_job["job_id"],
        "job_title": selected_job["job_title"],
        "method": method,
        "total_resumes_evaluated": len(resumes),
        "top_k": top_k,
        "results": results
    }