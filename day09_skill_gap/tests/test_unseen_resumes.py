import json
import pytest
from app.skill_extractor import extract_skills

with open("data/resumes.json", "r", encoding="utf-8") as f:
    resumes = json.load(f)["resumes"]

unseen_resume_cases = {
    "R011": ["Python", "FastAPI", "Django", "PostgreSQL"],
    "R012": ["Java", "Spring Boot", "Microservices", "Redis"],
    "R013": ["Python", "NLTK", "spaCy", "TF-IDF"],
    "R014": ["Python", "BERT", "PyTorch", "Deep Learning"],
    "R015": ["Python", "Semantic Search", "Word Embeddings", "TF-IDF"],
}

@pytest.mark.parametrize("resume_id, expected_skills", unseen_resume_cases.items())
def test_unseen_resume_skill_extraction(resume_id, expected_skills):
    resume = next(r for r in resumes if r["resume_id"] == resume_id)
    detected = extract_skills(resume["resume_text"])

    for skill in expected_skills:
        assert skill in detected, f"{skill} not detected in {resume_id}"
