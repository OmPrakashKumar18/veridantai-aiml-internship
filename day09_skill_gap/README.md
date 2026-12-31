# Day 9 – Skill Extraction & Skill-Gap Report

## Project Overview

A rule-based skill extraction and skill-gap analysis system that identifies skills from resumes and compares them with job descriptions.

The system highlights matched skills, missing skills and skill coverage percentage to assist human reviewers. It does not make automated hiring or rejection decisions.

## Dataset

- 20 synthetic resumes.
- 5 synthetic job descriptions.
- 89 canonical skills.
- 61 alternative skill names (aliases).
- 10 manually labelled resumes.

## Key Features

- Skill extraction using a custom skill taxonomy.
- Alias and alternative skill recognition.
- Case-insensitive and boundary-aware matching.
- Special handling for C, C++, C#, R and Go.
- Matched and missing skill identification.
- Skill coverage percentage calculation.
- Precision, Recall and F1-Score evaluation.
- FastAPI endpoint for individual skill-gap reports.

## Project Structure

```text
day09_skill_gap/
├── app/
├── data/
├── tests/
│   ├── test_main.py
│   └── test_unseen_resumes.py
├── docs/
├── requirements.txt
└── README.md
```

## Skill-Gap Analysis

For each resume-job combination, the system calculates:

- Matched skills
- Missing skills
- Required skill count
- Matched skill count
- Missing skill count
- Skill coverage percentage

A total of 100 skill-gap reports are generated from 20 resumes and 5 job descriptions.

### Coverage Calculation

Skill coverage represents the percentage of required job skills found in a resume.

## Evaluation Results

The extraction engine was evaluated against manually reviewed labels from 10 synthetic resumes.

### Historical Baseline

The initial evaluation, before subsequent refinement and restoration of the R007 ground-truth label, recorded:

| Metric | Result |
|---|---:|
| Precision | 98.41% |
| Recall | 95.38% |
| F1-Score | 96.88% |

### Corrected Evaluation

After restoring the R007 `Model Training` ground-truth label, the evaluation was recalculated against 131 manual labels.

| Metric | Result |
|---|---:|
| Total Manual Labels | 131 |
| True Positives | 130 |
| False Positives | 0 |
| False Negatives | 1 |
| Precision | 100.00% |
| Recall | 99.24% |
| F1-Score | 99.62% |

**Evaluation Method:** Micro-averaged Precision, Recall and F1-Score.

**Evaluation Limitation:** Extraction rules were refined using the same 10 manually labelled resumes. Therefore, these results do not represent independent real-world generalization performance.

## Unseen Resume Validation

The extractor was additionally tested on five resumes (R011–R015), which were not part of the original 10-resume evaluation set.

Validation covered backend development, Java technologies, NLP, deep learning, transformer models and semantic search.

These tests provide additional qualitative validation of extraction on unseen resume text.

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

The complete response also contains matched and missing skill lists.

### Error Handling

| Status Code | Description |
|---|---|
| 200 | Successful skill-gap report |
| 404 | Unknown job ID or resume ID |
| 422 | Invalid request or missing required fields |

### Swagger UI

`http://127.0.0.1:8000/docs`

## Installation and Execution

Install dependencies:

```bash
pip install -r requirements.txt
```

Run commands from the `day09_skill_gap` directory.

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

**18 pytest tests passed successfully.**

Test coverage includes:

- API success and error handling.
- C, C++, C#, R and Go skill detection.
- False-positive prevention.
- Skill extraction validation on five additional resumes (R011–R015).

## Error Analysis

Extraction issues and their corresponding improvements are documented in `docs/error_analysis.md`.

## Screenshots

Swagger API responses and pytest results are available in the `docs/` directory.

## Project Disclaimer

This project uses synthetic resume and job-description data. Its reports are intended to assist human reviewers and must not be treated as automated hiring or rejection decisions.