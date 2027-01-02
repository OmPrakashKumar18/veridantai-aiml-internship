# Day 10 – Explainable Resume Match Report

## Project Overview

Developed an explainable resume-job matching system that combines Day 8 hybrid similarity scores with Day 9 skill coverage scores to generate ranked resume match reports.

The system provides matched skills, missing skills, and plain-English explanations to support human review.

## Combined Score Formula

Combined Score = (0.5 × Normalized Hybrid Score) + (0.5 × Skill Coverage Score)

Both component scores are normalized between 0 and 1.

The combined weight was selected through evaluation using three training jobs (J001, J002, J003). The remaining two jobs (J004, J005) were reserved for final testing.

## Evaluation Results

Selected Combined Weight: **0.5**

| Job ID | Hybrid Precision@3 | Skill Coverage Precision@3 | Combined Precision@3 |
|---|---:|---:|---:|
| J004 | 100% | 100% | 100% |
| J005 | 100% | 100% | 100% |

All three weights (0.3, 0.5, and 0.7) achieved the same mean Precision@3 on the training jobs. Therefore, 0.5 was selected using the predefined tie-breaking rule.

The combined method matched both baseline methods on the test jobs; no improvement in Precision@3 was observed.

## Features

- Combined hybrid similarity and skill coverage scoring.
- Ranked resume-job match reports.
- Matched and missing skill identification.
- Plain-English match explanations.
- FastAPI endpoint: `POST /match-report`.
- Streamlit dashboard for interactive report exploration.
- Input validation and error handling.

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Check API status |
| POST | `/match-report` | Generate ranked match reports |

Example request:

```json
{
  "job_id": "J001",
  "top_k": 3
}
```

## Testing

Automated tests were implemented using Pytest.

**Result: 6 passed, 0 failed.**

Tests cover:
- Health endpoint.
- Successful match report generation.
- Unknown job ID handling.
- Invalid result count validation.
- Correct ranking order.
- Match explanation and skill details.

## Screenshots

### 1. Swagger API – Successful Match Report (J001)

The following five screenshots capture the complete successful API response for job ID `J001`, including ranked resumes, combined scores, skill coverage, matched skills, missing skills, and explanations.

**Screenshot 1**

![Swagger Successful Response 1](docs/day10_swagger_success_1.png)

**Screenshot 2**

![Swagger Successful Response 2](docs/day10_swagger_success_2.png)

**Screenshot 3**

![Swagger Successful Response 3](docs/day10_swagger_success_3.png)

**Screenshot 4**

![Swagger Successful Response 4](docs/day10_swagger_success_4.png)

**Screenshot 5**

![Swagger Successful Response 5](docs/day10_swagger_success_5.png)

### 2. API Validation and Error Handling

**Unknown Job ID – 404 Not Found**

![Unknown Job ID](docs/day10_swagger_unknown_job.png)

**Invalid Result Count – 422 Unprocessable Entity**

![Invalid Top K](docs/day10_swagger_invalid_top_k.png)

### 3. Automated Testing – Pytest

All six automated tests passed successfully.

![Pytest Results](docs/day10_pytest_results.png)

### 4. Streamlit Dashboard

**Interactive Dashboard**

![Streamlit Dashboard](docs/day10_streamlit_dashboard.png)

**Ranked Resume Match Reports**

![Streamlit Match Reports](docs/day10_streamlit_match_reports.png)

**Detailed Match Report**

![Streamlit Detailed Report](docs/day10_streamlit_detailed_report.png)

## Limitations

1. The evaluation uses a small synthetic dataset of 20 resumes and 5 job descriptions, so results may not generalize to real-world recruitment data.
2. Skill coverage depends on extracted skill information and may not capture contextual expertise, transferable skills, or actual candidate proficiency.

## Responsible Use

This system is designed to support human review. It does not make automated hiring, rejection, or selection decisions.

All evaluation data is synthetic.

## Technologies Used

Python, Sentence Transformers, Scikit-learn, FastAPI, Streamlit, Pytest, and Pandas.