# Day 8 - Smart Resume Matching: TF-IDF vs Sentence Embeddings vs Hybrid Scoring

## 1. Project Overview

This project focuses on improving resume-job matching by comparing traditional keyword-based matching with semantic similarity techniques.

It implements three matching approaches:

1. **TF-IDF:** Measures keyword-based similarity between resumes and job descriptions.
2. **Sentence Embeddings:** Uses the `all-MiniLM-L6-v2` model to understand semantic similarities between text.
3. **Hybrid Matching:** Combines TF-IDF and embedding scores to improve resume ranking.

The system also provides a REST API using FastAPI and evaluates matching performance using Precision@3.

## 2. Key Features

- Resume matching against multiple job descriptions.
- Comparison of TF-IDF and semantic embedding approaches.
- Hybrid scoring with configurable TF-IDF weights.
- Cosine similarity-based ranking.
- Precision@3 evaluation.
- REST API with three selectable matching methods.
- Automated testing using Pytest.
- Synthetic resume dataset for experimentation.

## 3. Technologies Used

- Python
- NumPy
- Scikit-learn
- Sentence Transformers
- all-MiniLM-L6-v2
- FastAPI
- Uvicorn
- Pytest
- JSON and CSV

## 4. Project Structure

```text
day08_semantic_matcher/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   └── matcher.py
│
├── data/
│   ├── resumes.json
│   ├── job_descriptions.json
│   └── relevance_labels.json
│
├── scripts/
│   └── evaluate.py
│
├── tests/
│   └── test_matcher.py
│
├── screenshots/
│
├── evaluation_results.csv
├── requirements.txt
└── README.md
```

## 5. Installation and Setup

Clone the repository:

```bash
git clone https://github.com/OmPrakashKumar18/veridantai-aiml-internship.git
```

Navigate to the project directory:

```bash
cd veridantai-aiml-internship/day08_semantic_matcher
```

Create a virtual environment:

```bash
python -m venv .venv
```

Activate the environment on Windows:

```bash
.venv\Scripts\activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Note: The Sentence Transformer model is downloaded automatically when first used. An internet connection is required for the initial download.

## 6. Matching Approaches

### A. TF-IDF Matching

Uses Term Frequency-Inverse Document Frequency to calculate keyword-based similarity between job descriptions and resumes.

### B. Sentence Embeddings

Uses the `all-MiniLM-L6-v2` sentence transformer model to generate semantic text representations.

Cosine similarity is used to rank resumes based on their semantic relevance to job descriptions.

### C. Hybrid Matching

Combines TF-IDF and sentence embedding similarity scores.

Formula:

Hybrid Score = (TF-IDF Weight × TF-IDF Score) + ((1 − TF-IDF Weight) × Embedding Score)

Three TF-IDF weights were evaluated:

- 0.3
- 0.5
- 0.7

## 7. API Usage

Start the FastAPI server:

```bash
uvicorn app.main:app --reload
```

Open Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

### POST /match

Example request:

```json
{
  "job_id": "J001",
  "method": "hybrid",
  "top_k": 3,
  "tfidf_weight": 0.5
}
```

Supported methods:

- `tfidf`
- `embedding`
- `hybrid`

The API returns ranked resumes with their similarity scores.

## 8. Evaluation Methodology

The system was evaluated using five job descriptions and manually assigned relevance labels.

Evaluation metric:

**Precision@3 = Relevant Resumes in Top 3 / 3**

Five configurations were evaluated:

- TF-IDF
- Sentence Embeddings
- Hybrid (30% TF-IDF)
- Hybrid (50% TF-IDF)
- Hybrid (70% TF-IDF)

## 9. Evaluation Results

Average Precision@3 across five job descriptions:

| Matching Method | Average Precision@3 |
|---|---:|
| TF-IDF | 93.33% |
| Sentence Embeddings | 100% |
| Hybrid (30% TF-IDF) | 100% |
| Hybrid (50% TF-IDF) | 100% |
| Hybrid (70% TF-IDF) | 93.33% |

The evaluation produced 25 records, covering all five jobs and five matching configurations.

### Key Observations

- Sentence embeddings improved the Python Developer ranking by identifying an additional relevant resume.
- Semantic matching identified R017 for the Data Scientist role, replacing R005 in the top three.
- For the Backend Developer role, R012 entered the embedding-based top three, replacing R001.
- Hybrid scoring achieved 100% average Precision@3 with TF-IDF weights of 0.3 and 0.5 on this dataset.

## 10. Dataset Limitations

- The dataset contains 20 synthetic resumes and 5 job descriptions.
- Relevance labels were assigned manually.
- The evaluation results are based on a small experimental dataset.
- The results should not be considered a guarantee of real-world recruitment performance.
- Larger and more diverse datasets are required for reliable generalization.

## 11. Testing

Automated tests were implemented using Pytest.

Run tests:

```bash
python -m pytest tests/test_matcher.py -v
```

Test coverage includes:

1. TF-IDF matching.
2. Sentence embedding matching.
3. Hybrid matching.
4. Invalid matching method.
5. Invalid job ID.
6. Invalid top_k value.

**Test Result: 6 Passed**

## 12. Evaluation Script

Run the evaluation script:

```bash
python scripts/evaluate.py
```

The script evaluates all five jobs using the five matching configurations and generates:

```text
evaluation_results.csv
```

## 13. Conclusion

This project demonstrates how semantic embeddings can improve resume-job matching beyond traditional keyword-based approaches.

The experimental results show that sentence embeddings and hybrid scoring achieved stronger Precision@3 performance than TF-IDF alone on the evaluated dataset.

The project provides a foundation for developing more intelligent and context-aware resume screening systems.

---

**Project:** Day 8 – Smart Resume Matching  
**Organization:** Veridant AI Solution Private Limited  
**Repository:** https://github.com/OmPrakashKumar18/veridantai-aiml-internship