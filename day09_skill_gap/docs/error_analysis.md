# Extraction Error Analysis

## 1. Semantic Variations and Missing Skill Detection

**Problem:**

The extraction engine initially failed to recognize certain skills because resumes used different wording from the canonical skill names.

Examples:
- "database-connected applications" was not recognized as Database Integration.
- "backend services" and "server-side applications" were not recognized as Backend Development.
- "performance evaluation" was not recognized as Model Evaluation.
- "automated ML pipelines" was not recognized as Automation.

**Impact:**

These variations caused false negatives during the initial evaluation.

**Solution:**

Added alternative names to the skill taxonomy so different expressions map to their canonical skills.

## 2. Overlapping Skill Detection

**Problem:**

Some skills appeared as part of longer skill phrases.

Examples:
- "Image Classification" could incorrectly trigger a separate Classification detection.
- "ML Pipelines" could incorrectly trigger Machine Learning because ML was an alias of Machine Learning.

**Impact:**

The extractor generated overlapping or incorrect skill predictions.

**Solution:**

Implemented phrase-aware matching and special exclusion rules to prevent shorter skill expressions from being incorrectly extracted inside longer phrases.

## 3. Ambiguous Acronyms and Job-Title Detection

**Problem:**

Short acronyms and job titles sometimes created false skill detections.

Examples:
- "Machine Learning Engineer" could cause Machine Learning to be detected even when it appeared only as a job title.
- The abbreviation "Go" could be confused with the ordinary English word "go".

**Impact:**

These ambiguities could produce false positive skill predictions.

**Solution:**

Added context-aware matching rules for ambiguous terms and special handling for programming language names and job-title occurrences.

## Evaluation Summary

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

**Limitation:** The dataset contains only 20 synthetic resumes and 5 synthetic job descriptions. Extraction rules were refined using the same 10 manually labelled resumes used for evaluation. Therefore, the revised scores represent performance on this evaluated dataset and should not be interpreted as independent real-world generalization performance.