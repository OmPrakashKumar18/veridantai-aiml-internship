## Evaluation Results – Precision@3

The resume matching system was evaluated against five job descriptions using manually defined relevance labels established before running the matching algorithm.

### Precision@3 Results

| Job ID | Job Role | Relevant Matches in Top 3 | Precision@3 |
|---|---|---:|---:|
| J001 | Python Developer | 2/3 | 66.67% |
| J002 | Data Scientist | 3/3 | 100.00% |
| J003 | Machine Learning Engineer | 3/3 | 100.00% |
| J004 | Backend Developer | 3/3 | 100.00% |
| J005 | NLP Engineer | 3/3 | 100.00% |

**Macro Average Precision@3: 93.33%**

### Ranking Error Analysis

Four ranking errors were identified during the full-ranking evaluation.

| Job Role | Resume ID | Rank | Error Type |
|---|---|---:|---|
| Python Developer | R002 | 3 | False Positive |
| Python Developer | R003 | 4 | False Negative |
| Backend Developer | R001 | 4 | False Negative |
| Backend Developer | R003 | 5 | False Negative |

### Explanation of Ranking Errors

**1. Python Developer – R002 (False Positive)**

The resume contains Python, Flask, SQL, automation and REST API-related keywords. These terms overlap with the job description and increase its TF-IDF similarity score. However, it does not demonstrate sufficiently strong coverage of some important backend requirements, making it a non-relevant match according to the predefined manual labels.

**2. Python Developer – R003 (False Negative)**

This resume includes Django, FastAPI, PostgreSQL, REST APIs, authentication and backend development experience. Despite its relevant skills, exact keyword frequencies and TF-IDF weighting placed it outside the Top 3.

**3. Backend Developer – R001 (False Negative)**

The resume demonstrates Python backend development, FastAPI, Django, PostgreSQL, Docker and REST APIs. However, the job description also emphasizes Java, Spring Boot and Microservices, which are not represented strongly in this resume.

**4. Backend Developer – R003 (False Negative)**

This resume contains Python, FastAPI, Django, PostgreSQL, MySQL, Redis and REST API experience. However, limited keyword overlap with Java, Spring Boot and Microservices reduced its ranking compared with other backend resumes.

### Key Evaluation Observations

1. TF-IDF identifies textual keyword overlap but does not fully understand semantic similarity.
2. Relevant resumes may receive lower rankings when job-specific terminology differs.
3. Candidates with partial skill overlap may receive unexpectedly high similarity scores.
4. Manual relevance judgments may differ from automated keyword-based rankings.
5. Precision@3 evaluates the quality of the first three results, not the complete ranking.

### Conclusion

The system achieved a macro-average Precision@3 of 93.33% across five job descriptions.

The evaluation demonstrates that TF-IDF and cosine similarity can provide useful baseline resume rankings. However, keyword-based matching has limitations when interpreting transferable skills and contextual job requirements.

## Fairness, Bias and Responsible Ranking

Automated resume ranking systems can introduce several risks:

1. TF-IDF keyword matching may overlook transferable skills and equivalent technical experience when candidates use different terminology.
2. Candidates with non-traditional career paths may receive lower rankings because their resumes contain fewer exact keywords from the job description.
3. Limited or unrepresentative datasets may produce ranking results that do not generalize to diverse real-world applicants.
4. Similarity scores measure textual overlap, not actual technical ability, professional potential or future job performance.
5. Automated ranking should support human decision-making rather than replace recruiters or determine hiring decisions independently.

### Fairness Measures Implemented

- Names, gender, age and college information are excluded from the resume dataset.
- Matching is based on job-related skills, technologies and experience descriptions.
- Manual relevance labels are established before algorithmic evaluation.
- Ranking results are evaluated using Precision@3.
- Human review is recommended before making recruitment decisions.