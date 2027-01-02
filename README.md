# Veridant AI/ML Internship Projects

A collection of Machine Learning projects completed during my AI and Machine Learning Internship at Veridant AI Solution Private Limited.

## Projects Overview

### Day 1 – Iris Flower Classification

Developed a Logistic Regression classification model to predict Iris flower species using four numerical features.

- Dataset: Iris Dataset (150 samples)
- Algorithm: Logistic Regression
- Train-Test Split: 80:20
- Test Accuracy: **96.67%**

### Day 2 – Titanic Survival Prediction

Performed data cleaning, preprocessing, exploratory data analysis, and classification using Logistic Regression and Decision Tree.

**Model Comparison**

| Model | Test Accuracy | Mean CV Accuracy |
|---|---:|---:|
| Logistic Regression | 80.45% | 78.68% |
| Decision Tree | 76.54% | 81.03% |

**Final Selection:** Decision Tree based on its higher cross-validation accuracy.

### Day 3 – Titanic Feature Engineering & Hyperparameter Tuning

Implemented an advanced ML workflow using feature engineering, preprocessing pipelines, Stratified Cross-Validation, and GridSearchCV.

**Engineered Features**
- Family Size
- Is Alone
- Fare per Person

**Best Random Forest Parameters**
- n_estimators: 200
- max_depth: 10
- min_samples_leaf: 2
- min_samples_split: 2

**Model Performance Comparison**

| Model | CV Mean | CV Std | Test Accuracy | Precision | Recall | F1 Score | ROC-AUC |
|---|---:|---:|---:|---:|---:|---:|---:|
| Logistic Regression | 79.49% | 1.92% | 80.45% | 78.33% | 68.12% | 72.87% | 85.07% |
| Tuned Decision Tree | 82.31% | 1.51% | 77.09% | 75.00% | 60.87% | 67.20% | 80.23% |
| Tuned Random Forest | 82.59% | 2.68% | 81.01% | 80.70% | 66.67% | 73.02% | 83.23% |

**Final Model Selection: Random Forest**

Random Forest achieved the highest cross-validation accuracy (82.59%), test accuracy (81.01%), and F1-score (73.02%).

However, its CV accuracy advantage over Decision Tree is only 0.28 percentage points, which is small relative to the fold-to-fold variability. Therefore, the results do not establish a clear performance advantage over Decision Tree.

**Top Feature Importances**

| Feature | Importance |
|---|---:|
| Sex (Female) | 0.187823 |
| Sex (Male) | 0.174756 |
| Fare per Person | 0.157631 |
| Fare | 0.140724 |
| Age | 0.132174 |

**Sample Predictions**

| Passenger | Survival Probability | Prediction |
|---|---:|---|
| Passenger 1 | 97.13% | Likely to Survive |
| Passenger 2 | 16.95% | Likely to Not Survive |

The trained Random Forest pipeline was saved using Joblib as `titanic_model.joblib`.


### Day 4 – California Housing Price Prediction

Developed a Machine Learning regression pipeline to predict median house values using the California Housing dataset.

- Dataset: California Housing Dataset (20,640 samples)
- Feature Engineering: 3 additional features
- Algorithms: Linear Regression, Ridge, Random Forest, Gradient Boosting
- Cross-Validation: 5-Fold KFold
- Hyperparameter Tuning: RandomizedSearchCV

**Final Model Performance**

| Metric | Result |
|---|---:|
| CV RMSE | 0.5090 |
| Test RMSE | 0.5021 |
| MAE | 0.3285 |
| R² Score | 0.8076 |

**Final Selection:** Tuned Random Forest Regressor based on its cross-validation and test performance.

The trained model was saved as `housing_model.joblib` using Joblib.


### Day 5 – Model Deployment: FastAPI, Pytest & Streamlit

Developed an end-to-end California Housing Price Prediction application by integrating the trained Day 4 Machine Learning model with FastAPI and Streamlit.

**Key Implementations:**
- Developed REST API using FastAPI.
- Implemented input validation using Pydantic.
- Created automated API tests using Pytest.
- Successfully passed all 4 automated test cases.
- Built an interactive Streamlit prediction interface.
- Added pinned dependencies and professional documentation.
- Captured Swagger, Pytest, and Streamlit screenshots.

**Technologies:** Python, FastAPI, Uvicorn, Scikit-learn, Pandas, NumPy, Pydantic, Pytest, HTTPX, Streamlit.

**Sample Prediction:** $418,938.29 USD

**Project Folder:** [Day 5 – Model API](day05_model_api/)

**Detailed Documentation:** [Day 5 README](day05_model_api/README.md)


### Day 6 – SMS Spam Classification

Developed an end-to-end SMS Spam Classification system using Natural Language Processing (NLP) and TF-IDF vectorization. Implemented and evaluated Multinomial Naive Bayes, Logistic Regression, and Linear SVM models, selecting Linear SVM as the best-performing model. Integrated the trained classifier with a FastAPI REST API and validated its functionality through automated Pytest cases.

**Key Result:** Achieved 98.45% test accuracy with the selected Linear SVM model.

**Highlights:**
- Text preprocessing and exploratory data analysis.
- Model comparison and performance evaluation.
- FastAPI-based SMS classification endpoint.
- Automated API testing and model serialization.

## Day 7 – Resume to Job Matching System

**Project:** AI-Based Resume-to-Job Matching using TF-IDF and Cosine Similarity.

**Key Deliverables:**
- Created 15 fictional resumes and 5 job descriptions.
- Implemented TF-IDF-based resume ranking and keyword matching.
- Achieved 93.33% Macro Average Precision@3.
- Analyzed 4 ranking errors and documented fairness considerations.
- Developed a FastAPI application with a `POST /match` endpoint.
- Successfully passed all 11 Pytest cases and tested all 5 job roles through Swagger UI.
- Configured an independent virtual environment and verified dependencies.
- Completed 3 GitHub commits and successfully pushed all changes.

**Detailed Documentation:** [Day 7 – Resume Matching System](./day07_resume_matcher/README.md)


## Day 8 – Smart Resume Matching: Semantic Embeddings & Hybrid Scoring

**Objective:** Developed an intelligent resume-job matching system by comparing traditional TF-IDF with semantic embeddings and hybrid scoring.

**Key Highlights:**
- Implemented TF-IDF and Sentence Transformers (`all-MiniLM-L6-v2`).
- Developed hybrid matching using three different scoring weights.
- Evaluated resume rankings using Precision@3 across five job descriptions.
- Integrated matching methods into a FastAPI REST API.
- Implemented automated testing with Pytest (6/6 tests passed).

**Evaluation Results:**

| Matching Method | Average Precision@3 |
|---|---:|
| TF-IDF | 93.33% |
| Sentence Embeddings | 100% |
| Hybrid (0.3) | 100% |
| Hybrid (0.5) | 100% |
| Hybrid (0.7) | 93.33% |

**Technologies:** Python, Scikit-learn, Sentence Transformers, FastAPI, Pytest.

**Project Directory:** [`day08_semantic_matcher/`](day08_semantic_matcher/)

**Detailed Documentation:** [Day 8 README](day08_semantic_matcher/README.md)


### Day 9 – Skill Extraction & Skill-Gap Analysis

- Developed a skill extraction engine with **89 canonical skills and 61 alternative names**.
- Extracted skills from 20 synthetic resumes and 5 job descriptions.
- Implemented skill-gap analysis to identify matched skills, missing skills and skill coverage percentage.
- Evaluated extraction performance using 10 manually labelled resumes, achieving **100% Precision and Recall** on the evaluation dataset.
- Developed a FastAPI `POST /skill-gap` endpoint with error handling.
- Added 7 pytest tests, all successfully passed.

**Project:** [Day 9 – Skill Extraction & Skill-Gap Report](day09_skill_gap/README.md)


### Day 10 – Explainable Resume Match Report

**Objective:** Developed an explainable resume matching system that combines semantic similarity and skill coverage to generate transparent, ranked candidate reports.

**Key Implementations:**
- Implemented a combined scoring approach using Hybrid Similarity and Skill Coverage scores.
- Evaluated different scoring weights (0.3, 0.5, and 0.7) and selected 0.5 using a predefined tie-breaking strategy.
- Developed a FastAPI endpoint (`POST /match-report`) to generate explainable resume match reports.
- Built an interactive Streamlit dashboard to view ranked candidates, matched skills, missing skills, and score breakdowns.
- Added input validation and error handling for invalid requests and unknown job IDs.
- Implemented automated API tests.

**Evaluation Results:**
- Training evaluation: All three weight configurations achieved a mean Precision@3 of 100%.
- Test evaluation: The combined method achieved 100% Precision@3 for both J004 and J005.
- The combined approach matched the performance of both individual baselines on the test jobs.

**Testing:** 6 automated tests passed successfully.

**Technologies:** Python, Sentence Transformers, Scikit-learn, FastAPI, Streamlit, Pandas, Pytest.

**Detailed Documentation:** [Day 10 – Explainable Resume Match Report](day10_match_report/README.md)


## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Jupyter Notebook
- Git & GitHub
- FastAPI – REST API Development and Model Serving
- Uvicorn – ASGI Server
- Pydantic – Request and Response Validation
- Pytest – Automated Testing
- HTTPX2 – API Testing Client
- FastAPI TestClient – API Endpoint Testing
- Streamlit – Interactive Prediction and Resume Matching Dashboard
- Requests – HTTP Communication
- Natural Language Processing (NLP) – Text Processing
- TF-IDF Vectorization – Text Feature Extraction
- Cosine Similarity – Resume-to-Job Matching and Ranking
- Multinomial Naive Bayes – Text Classification
- Logistic Regression – Classification Model
- Linear Support Vector Machine (SVM) – Classification Model
- Swagger UI – Interactive API Documentation and Testing
- OpenAPI – API Specification and Documentation
- JSON – Dataset Storage and Management
- Python Virtual Environment (venv) – Dependency Isolation
- Sentence Transformers – Semantic Embedding Generation
- all-MiniLM-L6-v2 – Pre-trained Sentence Transformer Model
- Hybrid Scoring – Weighted Combination of TF-IDF and Embedding Similarity Scores
- Semantic Similarity – Context-Aware Resume-to-Job Matching
- CSV – Evaluation Results and Performance Reporting
- Regular Expressions (Regex) – Boundary-Aware and Context-Aware Skill Matching
- Rule-Based Skill Extraction – Automated Resume and Job Skill Identification
- Skill Taxonomy & Alias Mapping – Canonical Skills and Alternative Name Recognition
- Micro-Averaged Evaluation – Extraction Performance Measurement
- Precision, Recall and F1-Score – Skill Extraction Evaluation
- Skill-Gap Analysis – Matched Skills, Missing Skills and Skill Coverage Calculation
- Combined Scoring – Weighted Combination of Hybrid Similarity and Skill Coverage Scores
- Explainable AI (XAI) – Transparent Resume Matching and Score Interpretation
- Precision@K – Top-K Resume Ranking Evaluation
- Matplotlib/Pandas CSV Reporting – Evaluation Result Analysis

## Project Structure

```text
veridantai-aiml-internship/
│
├── day01_iris.ipynb
├── day02_titanic.ipynb
├── day03_titanic_tuning.ipynb
├── day04_housing_regression.ipynb
│
├── day05_model_api/
│   ├── app/
│   │   └── main.py
│   ├── tests/
│   │   └── test_api.py
│   ├── docs/
│   │   ├── pytest_results.png
│   │   ├── streamlit_app.png
│   │   └── swagger_prediction.png
│   ├── streamlit_app.py
│   ├── requirements.txt
│   ├── README.md
│   └── .gitignore
│
├── day06_spam_classifier/
│   ├── app/
│   │   └── main.py
│   ├── data/
│   │   └── SMSSpamCollection
│   ├── models/
│   │   └── spam_classifier.joblib
│   ├── notebooks/
│   │   └── spam_analysis.ipynb
│   ├── screenshots/
│   │   ├── day06_pytest_results.png
│   │   ├── swagger_overview.png
│   │   ├── swagger_ham_test.png
│   │   └── swagger_spam_test.png
│   ├── src/
│   │   ├── train.py
│   │   └── predict.py
│   ├── tests/
│   │   └── test_api.py
│   ├── requirements.txt
│   ├── README.md
│   └── .gitignore
│
├── day07_resume_matcher/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── matcher.py
│   │   └── schemas.py
│   ├── data/
│   │   ├── resumes.json
│   │   ├── job_descriptions.json
│   │   └── relevance_labels.json
│   ├── tests/
│   │   ├── __init__.py
│   │   ├── test_api.py
│   │   └── test_matcher.py
│   ├── screenshots/
│   │   ├── day07_pytest_results.png
│   │   ├── swagger_python_developer_1.png
│   │   ├── swagger_python_developer_2.png
│   │   ├── swagger_python_developer_3.png
│   │   ├── swagger_data_scientist_1.png
│   │   ├── swagger_data_scientist_2.png
│   │   ├── swagger_data_scientist_3.png
│   │   ├── swagger_ml_engineer_1.png
│   │   ├── swagger_ml_engineer_2.png
│   │   ├── swagger_ml_engineer_3.png
│   │   ├── swagger_backend_developer_1.png
│   │   ├── swagger_backend_developer_2.png
│   │   ├── swagger_backend_developer_3.png
│   │   ├── swagger_nlp_engineer_1.png
│   │   ├── swagger_nlp_engineer_2.png
│   │   └── swagger_nlp_engineer_3.png
│   ├── scripts/
│   │   └── evaluate.py
│   ├── requirements.txt
│   ├── README.md
│   └── .gitignore
│
├── day08_semantic_matcher/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   └── matcher.py
│   ├── data/
│   │   ├── resumes.json
│   │   ├── job_descriptions.json
│   │   └── relevance_labels.json
│   ├── scripts/
│   │   └── evaluate.py
│   ├── tests/
│   │   └── test_matcher.py
│   ├── screenshots/
│   │   ├── day08_pytest_results.png
│   │   ├── day08_swagger_response_1.png
│   │   ├── day08_swagger_response_2.png
│   │   └── day08_swagger_response_3.png
│   ├── evaluation_results.csv
│   ├── requirements.txt
│   └── README.md
│
├── day09_skill_gap/
│   ├── app/
│   │   ├── __init__.py
│   │   ├── main.py
│   │   ├── skill_extractor.py
│   │   ├── extract_dataset.py
│   │   ├── skill_gap.py
│   │   └── evaluate_extraction.py
│   ├── data/
│   │   ├── resumes.json
│   │   ├── job_descriptions.json
│   │   ├── skills.json
│   │   ├── manual_labels.json
│   │   ├── extracted_skills.json
│   │   ├── skill_gap_reports.json
│   │   ├── evaluation_report.json
│   │   └── evaluation_report_baseline.json
│   ├── tests/
│   │   └── test_main.py
│   ├── docs/
│   │   ├── error_analysis.md
│   │   ├── day09_pytest_results.png
│   │   ├── day09_swagger_success_1.png
│   │   ├── day09_swagger_success_2.png
│   │   ├── day09_swagger_unknown_job.png
│   │   ├── day09_swagger_unknown_resume.png
│   │   ├── day09_swagger_no_matching_skills_1.png
│   │   └── day09_swagger_no_matching_skills_2.png
│   └── README.md
│
├── day10_match_report/
│   ├── app/
│   │   ├── combined_matcher.py
│   │   ├── main.py
│   │   └── streamlit_app.py
│   ├── scripts/
│   │   └── evaluate.py
│   ├── tests/
│   │   └── test_api.py
│   ├── docs/
│   │   ├── day10_pytest_results.png
│   │   ├── day10_streamlit_dashboard.png
│   │   ├── day10_streamlit_detailed_report.png
│   │   ├── day10_streamlit_match_reports.png
│   │   ├── day10_swagger_invalid_top_k.png
│   │   ├── day10_swagger_success_1.png
│   │   ├── day10_swagger_success_2.png
│   │   ├── day10_swagger_success_3.png
│   │   ├── day10_swagger_success_4.png
│   │   ├── day10_swagger_success_5.png
│   │   └── day10_swagger_unknown_job.png
│   ├── evaluation_results.csv
│   └── README.md
│
├── titanic_model.joblib
├── housing_model.joblib
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation and Setup

**1. Clone the Repository**

```bash
git clone https://github.com/OmPrakashKumar18/veridantai-aiml-internship.git
```

**2. Navigate to the Project Directory**

```bash
cd veridantai-aiml-internship
```

**3. Install Dependencies**

```bash
pip install -r requirements.txt
```

**4. Launch Jupyter Notebook**

```bash
jupyter notebook
```

Open the required notebook to explore the implementation.

## Key Learnings

### Data Analysis and Machine Learning
- Data Cleaning and Preprocessing
- Exploratory Data Analysis (EDA)
- Data Visualization
- Classification and Regression Algorithms
- Feature Engineering
- Machine Learning Pipelines
- Stratified Cross-Validation and K-Fold Cross-Validation
- Hyperparameter Tuning using GridSearchCV and RandomizedSearchCV
- Model Evaluation, ROC-AUC and Regression Metrics
- Feature Importance Analysis
- Model Saving, Serialization and Prediction

### NLP and Text Classification
- Natural Language Processing (NLP) for Text Processing and Analysis
- TF-IDF Vectorization for Text Feature Extraction
- Stop Words Removal and Text Preprocessing
- Handling Imbalanced Text Datasets
- Comparison of Multinomial Naive Bayes, Logistic Regression and Linear SVM
- Precision, Recall and F1-Score Analysis
- NLP Model Serialization and Reusable Prediction Systems
- End-to-End SMS Spam Classification and API Integration

### Intelligent Resume Matching and Semantic Search
- Resume-to-Job Matching using TF-IDF and Cosine Similarity
- Sentence Embeddings using `all-MiniLM-L6-v2`
- Semantic Similarity and Context-Aware Text Matching
- Resume Ranking and Top-K Candidate Retrieval
- Hybrid Scoring by Combining TF-IDF and Embedding Similarity
- Weighted Hybrid Matching and Performance Comparison
- Manual Relevance Labeling for Ranking Evaluation
- Precision@3 Evaluation and Macro-Average Performance Analysis
- Ranking Comparison and Analysis of Changed Results
- Ranking Error Analysis, including False Positives and False Negatives
- Matched Keyword Extraction and Similarity Score Interpretation
- Dataset Limitations and Evaluation of Small Synthetic Datasets
- Fairness, Bias Awareness and Responsible AI in Automated Resume Screening
- JSON-Based Dataset Management and Validation

### Skill Extraction and Skill-Gap Analysis
- Rule-Based Skill Extraction using Regular Expressions (Regex)
- Development of a Skill Taxonomy with 89 Canonical Skills and 61 Alternative Names
- Skill Alias Mapping and Canonical Skill Normalization
- Case-Insensitive, Boundary-Aware and Context-Aware Skill Matching
- Handling Ambiguous Programming Languages such as C, C++, C#, R and Go
- Semantic Skill Variations and Alternative Phrase Recognition
- Manual Ground Truth Creation and Skill Labeling for Resume Evaluation
- Automated Skill Extraction from Resumes and Job Descriptions
- Matched Skills and Missing Skills Identification
- Skill Coverage Percentage Calculation
- Generating Skill-Gap Reports for Multiple Resume–Job Combinations
- Micro-Averaged Precision, Recall and F1-Score Evaluation
- Extraction Error Analysis, including False Positives and False Negatives
- Improving Extraction Accuracy through Alias Expansion and Matching Rules
- Understanding Evaluation Limitations and Small Synthetic Datasets

### Explainable Resume Matching and Evaluation
- Combining Hybrid Similarity and Skill Coverage Scores
- Weighted Combined Scoring for Resume Ranking
- Normalizing and Interpreting Different Matching Score Components
- Comparing Combined Matching Performance with Individual Baselines
- Weight Selection using Training Evaluation and a Predefined Tie-Breaking Strategy
- Train-Test Separation for Ranking Evaluation
- Precision@K-Based Evaluation of Combined Resume Matching
- Explainable AI (XAI) for Transparent Candidate Ranking
- Generating Human-Readable Resume Match Reports
- Interpreting Matched Skills, Missing Skills and Score Breakdowns
- Understanding the Role of Explainability in AI-Assisted Recruitment
- Analyzing Evaluation Results Without Assuming Performance Improvements

### Backend Development and API Integration
- Machine Learning Model Deployment
- REST API Development using FastAPI
- Input and Output Validation using Pydantic
- API Method Selection and Request Validation
- Model Caching and Efficient Resource Management
- Automated API Testing using Pytest and FastAPI TestClient
- API Testing with HTTPX
- Interactive Web Applications using Streamlit
- Model Integration with Backend Services
- Swagger UI and OpenAPI-Based API Documentation and Testing
- Developing POST APIs for Resume Skill-Gap Analysis and Explainable Match Reports
- HTTP Status Code Handling (200, 404 and 422)
- API Error Handling and Validation for Invalid or Unknown IDs
- Building Interactive Candidate Ranking and Match Report Dashboards

### Software Engineering and Development Workflow
- Dependency Management, Version Pinning and Virtual Environments
- Independent Project Environment Setup and Dependency Verification
- Reproducible Application Development
- Unit Testing and API Integration Testing using Pytest
- Organizing End-to-End AI/ML Projects with Modular Architecture
- Git Version Control, Commit and Push Workflow
- Project Documentation and Evaluation Reporting
- Maintaining Clean Project Structure and Reusable Code
- Maintaining Evaluation Baselines and Comparing Performance Improvements
- Creating Technical Documentation, API Screenshots and Test Reports
- Building End-to-End Explainable AI Applications with Modular Components
- Integrating Machine Learning, Backend APIs and Interactive Frontend Dashboards

## Author

**Om Prakash Kumar**

AI & Machine Learning Intern  
Veridant AI Solution Private Limited

GitHub: https://github.com/OmPrakashKumar18

---

*This repository documents my practical learning and Machine Learning projects completed during the Veridant AI/ML Internship.*