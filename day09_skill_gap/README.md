# Day 9 – Skill Extraction & Skill-Gap Report

## Project Overview

A rule-based skill extraction and skill-gap analysis system that identifies the skills available in resumes and compares them with the required skills in job descriptions.

The system supports human reviewers by highlighting matched skills, missing skills and skill coverage percentage. It does not make automated hiring or rejection decisions.

## Dataset

- 20 synthetic resumes.
- 5 synthetic job descriptions.
- 89 canonical skills.
- 61 alternative skill names (aliases).
- 10 manually labelled resumes containing 130 skill annotations.

## Key Features

- Skill extraction using a custom skill taxonomy.
- Alternative name and alias recognition.
- Case-insensitive and boundary-aware matching.
- Special handling for C, C++, C#, R and Go.
- Matched and missing skill identification.
- Skill coverage percentage calculation.
- Precision, Recall and F1-Score evaluation.
- FastAPI endpoint for individual skill-gap reports.

## Project Structure

```text
day09_skill_gap/
│
├── app/
│   ├── __init__.py
│   ├── main.py
│   ├── skill_extractor.py
│   ├── extract_dataset.py
│   ├── skill_gap.py
│   └── evaluate_extraction.py
│
├── data/
│   ├── resumes.json
│   ├── job_descriptions.json
│   ├── skills.json
│   ├── manual_labels.json
│   ├── extracted_skills.json
│   ├── skill_gap_reports.json
│   ├── evaluation_report.json
│   └── evaluation_report_baseline.json
│
├── tests/
│   └── test_main.py
│
├── docs/
│   ├── error_analysis.md
│   ├── day09_swagger_success_1.png
│   ├── day09_swagger_success_2.png
│   ├── day09_swagger_unknown_job.png
│   ├── day09_swagger_unknown_resume.png
│   ├── day09_swagger_no_matching_skills_1.png
│   ├── day09_swagger_no_matching_skills_2.png
│   └── day09_pytest_results.png
│
└── README.md
```

## Skill-Gap Analysis

For each resume-job combination, the system calculates:

- Matched Skills
- Missing Skills
- Required Skill Count
- Matched Skill Count
- Missing Skill Count
- Skill Coverage Percentage

A total of 100 skill-gap reports are generated from 20 resumes and 5 job descriptions.

### Coverage Calculation

Skill coverage represents the percentage of required job skills found in a resume.

## Evaluation Results

The extraction engine was evaluated against manually reviewed labels from 10 synthetic resumes.

| Metric | Initial Evaluation | Revised Evaluation |
|---|---:|---:|
| True Positives | 124 | 130 |
| False Positives | 2 | 0 |
| False Negatives | 6 | 0 |
| Precision | 98.41% | 100.00% |
| Recall | 95.38% | 100.00% |
| F1-Score | 96.88% | 100.00% |

**Evaluation Method:** Micro-averaged Precision, Recall and F1-Score.

**Evaluation Limitation:** The extraction rules were refined using the same 10 manually labelled resumes used for evaluation. Therefore, the revised 100% scores represent performance on this evaluated synthetic dataset, not independent real-world generalization performance.

## API Documentation

### POST /skill-gap

Generates a skill-gap report for a specified resume and job description.

**Request:**

```json
{
  "job_id": "J001",
  "resume_id": "R001"
}
```

**Successful Response:** HTTP 200 OK

The example below shows the result for J001 and R001.

```json
{
  "job_id": "J001",
  "job_title": "Python Developer",
  "resume_id": "R001",
  "required_skill_count": 15,
  "matched_skill_count": 13,
  "missing_skill_count": 2,
  "skill_coverage_percentage": 86.67
}
```

The complete response also contains the matched and missing skill lists.

### Error Handling

| Status Code | Description |
|---|---|
| 200 | Successful skill-gap report |
| 404 | Unknown job ID or resume ID |
| 422 | Invalid request or missing required fields |

### Swagger UI

```text
http://127.0.0.1:8000/docs
```

## Installation and Execution

Install dependencies:

```bash
pip install fastapi uvicorn pytest
```

Run the commands from the `day09_skill_gap` directory.

Generate extracted skills:

```bash
python -m app.extract_dataset
```

Generate skill-gap reports:

```bash
python -m app.skill_gap
```

Run extraction evaluation:

```bash
python -m app.evaluate_extraction
```

Start the API:

```bash
python -m uvicorn app.main:app --reload
```

Run tests:

```bash
python -m pytest -v
```

## Test Results

Seven API-level pytest tests passed successfully.

```text
7 passed in 1.09s
```

Tests cover successful requests, unknown IDs, resumes with no matching skills and invalid request data.

## Error Analysis

Three major extraction issues and their solutions are documented in:

`docs/error_analysis.md`

## Screenshots

Swagger API responses and pytest results are available in the `docs/` directory.

## Project Disclaimer

This project uses synthetic resume and job-description data. Its reports are intended to assist human reviewers and must not be treated as automated hiring or rejection decisions.