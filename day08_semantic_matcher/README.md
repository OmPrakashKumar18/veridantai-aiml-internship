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

The resume matching system was evaluated across five job descriptions using five matching configurations:

1. TF-IDF
2. Sentence Embeddings
3. Hybrid (30% TF-IDF)
4. Hybrid (50% TF-IDF)
5. Hybrid (70% TF-IDF)

### A. Per-Job Precision@3 Comparison

The following table presents the Precision@3 results for each job description across all five matching configurations.

| Job Description | TF-IDF | Embedding | Hybrid (0.3) | Hybrid (0.5) | Hybrid (0.7) |
|---|---:|---:|---:|---:|---:|
| Python Developer | 66.67% | 100% | 100% | 100% | 66.67% |
| Data Scientist | 100% | 100% | 100% | 100% | 100% |
| Machine Learning Engineer | 100% | 100% | 100% | 100% | 100% |
| Backend Developer | 100% | 100% | 100% | 100% | 100% |
| NLP Engineer | 100% | 100% | 100% | 100% | 100% |
| **Average** | **93.33%** | **100%** | **100%** | **100%** | **93.33%** |

The evaluation generated 25 records, covering five job descriptions and five matching configurations.

### B. Analysis of Ranking Changes

Sentence embeddings identified several ranking changes compared with traditional TF-IDF matching.

**1. Python Developer (J001)**

- TF-IDF Top 3: R001, R011, R002
- Embedding Top 3: R001, R003, R011

Resume R003 describes Python software development, Django REST Framework, FastAPI, backend services and database integration. Semantic matching identified its stronger contextual alignment with the Python Developer role, replacing R002 in the Top 3.

This change improved Precision@3 from 66.67% to 100%.

**2. Data Scientist (J002)**

- TF-IDF Top 3: R004, R005, R006
- Embedding Top 3: R004, R006, R017

Resume R017 describes data preparation, statistical analysis, predictive modeling and analytical problem-solving using different wording. Sentence embeddings identified these contextual similarities and ranked R017 in the Top 3 instead of R005.

Both resumes are relevant according to the manual labels, so Precision@3 remained 100%.

**3. Backend Developer (J004)**

- TF-IDF Top 3: R011, R010, R001
- Embedding Top 3: R010, R011, R012

Resume R012 highlights distributed systems, microservices, database integration and scalable backend applications. Embedding-based matching recognized these related concepts and ranked R012 in the Top 3 instead of R001.

Both resumes are relevant according to the manual labels, so Precision@3 remained 100%.

These examples demonstrate how semantic embeddings can identify relevant experience even when the wording differs from the job description.

### C. Hybrid Scoring Analysis

Hybrid matching combines keyword-based TF-IDF scores with semantic embedding scores.

The following TF-IDF weights were evaluated:

- 0.3: 30% TF-IDF and 70% Embedding
- 0.5: 50% TF-IDF and 50% Embedding
- 0.7: 70% TF-IDF and 30% Embedding

Hybrid configurations with weights 0.3 and 0.5 achieved 100% average Precision@3. The configuration with weight 0.7 achieved 93.33%.

This indicates that the balance between keyword matching and semantic similarity can influence resume rankings.

### D. Key Observations

- TF-IDF achieved 93.33% average Precision@3.
- Sentence embeddings achieved 100% average Precision@3.
- Hybrid scoring with TF-IDF weights of 0.3 and 0.5 also achieved 100%.
- Hybrid scoring with a TF-IDF weight of 0.7 achieved 93.33%.
- Semantic matching changed the Top 3 rankings for Python Developer, Data Scientist and Backend Developer roles.

### E. Evaluation Limitations

The results are based on a small experimental dataset containing 20 synthetic resumes and five job descriptions. Relevance labels were assigned manually, and therefore may involve subjective judgments.

A small dataset can produce optimistic evaluation scores because a few ranking changes can significantly affect the average Precision@3. These results should not be considered a guarantee of real-world recruitment performance. Larger, more diverse datasets and real-world evaluations are required to assess the system's generalization ability.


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