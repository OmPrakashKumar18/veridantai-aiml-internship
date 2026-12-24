# Day 6 – SMS Spam Classification Using TF-IDF and FastAPI

## Project Overview

This project implements an end-to-end SMS Spam Detection system using Natural Language Processing (NLP) and Machine Learning.

The system classifies incoming SMS messages into two categories:

- **Ham:** Legitimate SMS messages.
- **Spam:** Unwanted or fraudulent SMS messages.

Three machine learning algorithms are evaluated using TF-IDF vectorization. The best-performing model, Linear Support Vector Machine (Linear SVM), is integrated into a FastAPI application for real-time text classification.

## Project Objectives

- Perform Exploratory Data Analysis (EDA) on the UCI SMS Spam Collection dataset.
- Analyze class balance, duplicate records, and message characteristics.
- Build TF-IDF pipelines using three machine learning algorithms.
- Perform stratified train-test splitting and 5-fold cross-validation.
- Evaluate models using Precision, Recall, F1-Score, and Accuracy.
- Analyze confusion matrices and 10 incorrect predictions.
- Deploy the trained model using FastAPI.
- Implement automated API tests using Pytest.

## Dataset Information

**Dataset:** UCI SMS Spam Collection

**Source:** [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/228/sms+spam+collection)

**Original Records:** 5,574

**Features:**
- `label`: Target category (ham or spam).
- `message`: SMS text content.

### Dataset Class Distribution

| Category | Messages | Percentage |
|---|---:|---:|
| Ham | 4,827 | 86.6% |
| Spam | 747 | 13.4% |
| Total | 5,574 | 100% |

### Data Quality Analysis

| Metric | Result |
|---|---:|
| Total Records | 5,574 |
| Duplicate Records | 403 |
| Duplicate Percentage | 7.23% |
| Unique Message Texts | 5,171 |
| Missing Values | 0 |
| Conflicting Labels | 0 |

Exact duplicate records were removed before model development.

The cleaned dataset contained 5,171 records.

## Exploratory Data Analysis – Key Insights

Five important numerical findings from the dataset:

**1. Class Imbalance**

- Ham messages: 4,827 (86.6%).
- Spam messages: 747 (13.4%).
- Ham-to-Spam ratio: 6.46:1.

**2. Duplicate Records**

- 403 duplicate records were identified.
- Duplicate percentage: 7.23%.
- 5,171 unique message texts remained.

**3. Average Character Length**

- Ham: 71.47 characters.
- Spam: 138.68 characters.
- Spam messages are approximately 1.94 times longer on average.

**4. Average Word Count**

- Ham: 14.30 words.
- Spam: 23.91 words.
- Spam messages contain approximately 1.67 times more words on average.

**5. Median Character Length**

- Ham: 52 characters.
- Spam: 149 characters.
- Spam messages have approximately 2.87 times the median character length.

**Additional Observation:** The longest Ham message contained 910 characters, compared with 223 characters for the longest Spam message.

## Data Preprocessing

The following preprocessing and preparation steps were performed:

- Removed 403 exact duplicate records.
- Separated SMS messages and classification labels.
- Used an 80:20 stratified train-test split.
- Applied TF-IDF vectorization.
- Used bigram features through `ngram_range=(1, 2)`.
- Configured reproducible random states.

### Train-Test Split

| Dataset | Samples |
|---|---:|
| Training | 4,136 |
| Testing | 1,035 |
| Total | 5,171 |

## Machine Learning Models

Three classification algorithms were implemented:

1. Multinomial Naive Bayes
2. Logistic Regression
3. Linear Support Vector Machine (Linear SVM)

Each model uses a Scikit-learn Pipeline combining TF-IDF vectorization and classification.

### Stratified 5-Fold Cross-Validation Results

| Model | Precision | Recall | F1-Score | Accuracy |
|---|---:|---:|---:|---:|
| Linear SVM | 98.36% | 91.18% | 94.61% | 98.69% |
| Logistic Regression | 99.75% | 69.91% | 82.13% | 96.18% |
| Naive Bayes | 100.00% | 68.00% | 80.90% | 95.96% |

### Test Dataset Evaluation

| Model | Accuracy | Precision | Recall | F1-Score |
|---|---:|---:|---:|---:|
| Linear SVM | 98.45% | 99.15% | 88.55% | 93.55% |
| Logistic Regression | 96.33% | 100.00% | 70.99% | 83.04% |
| Naive Bayes | 96.33% | 100.00% | 70.99% | 83.04% |

### Final Model Selection

Linear SVM was selected as the final model based on its overall evaluation performance.

It achieved:

- Test Accuracy: 98.45%
- Test Precision: 99.15%
- Test Recall: 88.55%
- Test F1-Score: 93.55%

The trained TF-IDF and Linear SVM pipeline was saved using Joblib.

**Saved Model:** `models/spam_classifier.joblib`

## Confusion Matrix – Linear SVM

| Actual / Predicted | Ham | Spam |
|---|---:|---:|
| Ham | 903 | 1 |
| Spam | 15 | 116 |

The model correctly identified 116 Spam messages and 903 Ham messages.

It produced 15 False Negatives and 1 False Positive.

## Error Analysis

A total of 16 incorrect predictions were identified for Linear SVM.

Ten representative incorrect predictions were examined:

- 9 False Negatives.
- 1 False Positive.

The analysis identified challenges involving promotional messages, informal language, abbreviations, unusual spelling, and ambiguous textual context.

## Why Accuracy Alone Can Be Misleading

The dataset contains 86.6% Ham messages and only 13.4% Spam messages.

A model predicting every message as Ham could still achieve approximately 86.6% accuracy while failing to identify Spam messages.

Therefore, Precision, Recall, and F1-Score were considered alongside Accuracy during model evaluation.

## FastAPI Deployment

The trained Linear SVM model is integrated into a FastAPI application.

### Available Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | API health check |
| POST | `/classify` | Classify an SMS message |

### Example API Request

**Endpoint:** `POST /classify`

```json
{
  "message": "Congratulations! You have won a free prize. Call now to claim your reward."
}
```

### Example API Response

```json
{
  "message": "Congratulations! You have won a free prize. Call now to claim your reward.",
  "prediction": "spam",
  "model": "Linear SVM"
}
```

The API returns the model's predicted class without presenting an uncalibrated SVM decision score as a probability.

## Project Structure

```text
day06_spam_classifier/
│
├── app/
│   └── main.py
│
├── data/
│   └── SMSSpamCollection
│
├── models/
│   └── spam_classifier.joblib
│
├── notebooks/
│   └── spam_analysis.ipynb
│
├── screenshots/
│   ├── day06_pytest_results.png
│   ├── swagger_ham_test.png
│   └── swagger_spam_test.png
│
├── src/
│   ├── train.py
│   └── predict.py
│
├── tests/
│   └── test_api.py
│
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/OmPrakashKumar18/veridantai-aiml-internship.git
```

### 2. Navigate to the Project Directory

```bash
cd veridantai-aiml-internship/day06_spam_classifier
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

For Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

## Run the FastAPI Application

From the `day06_spam_classifier` directory, execute:

```bash
python -m uvicorn app.main:app --reload
```

The API will be available at:

`http://127.0.0.1:8000`

### Swagger Documentation

Open the interactive API documentation:

`http://127.0.0.1:8000/docs`

## Run Automated Tests

Execute:

```bash
python -m pytest tests/test_api.py -v
```

### Automated Testing Results

| Test Case | Result |
|---|---|
| Spam Classification | PASSED |
| Ham Classification | PASSED |
| Empty Message Validation | PASSED |
| Missing Message Validation | PASSED |
| Whitespace Message Validation | PASSED |

**Final Test Result: 5 passed**

## Screenshots

The `screenshots/` directory contains:

- Pytest automated testing results.
- Swagger UI Spam classification response.
- Swagger UI Ham classification response.

## Technologies Used

- Python 3.15
- Pandas
- NumPy
- Scikit-learn
- TF-IDF
- Multinomial Naive Bayes
- Logistic Regression
- Linear SVM
- Matplotlib
- Seaborn
- FastAPI
- Uvicorn
- Joblib
- Pytest
- HTTPX2

## GitHub Repository

[Veridant AI/ML Internship Repository](https://github.com/OmPrakashKumar18/veridantai-aiml-internship)

## Conclusion

This project demonstrates an end-to-end SMS Spam Classification workflow, including dataset analysis, text preprocessing, machine learning model comparison, model evaluation, error analysis, model serialization, API development, and automated testing.

The Linear SVM model achieved the best overall performance among the evaluated classifiers and was successfully integrated into a FastAPI application.

**Project Status: Core Implementation and API Testing Completed.**

## Error Analysis and Misclassification Review

### Overview

The Linear SVM classifier produced 16 misclassified predictions on the test dataset. The first 10 misclassified SMS messages were examined to identify potential causes of classification errors.

All 10 reviewed messages were actual spam messages incorrectly classified as ham, representing False Negative predictions.

### Misclassification Analysis

| No. | Misclassification Case | Potential Reason |
|---|---|---|
| 1 | Adult video promotional message | Unusual URL patterns and uncommon text features reduced classification accuracy. |
| 2 | Ringtone notification | Service-notification wording and spelling variations resembled legitimate messages. |
| 3 | Burger King promotional offer | Brand-related and sports-related vocabulary resembled ordinary marketing communication. |
| 4 | New Year event ticket promotion | Event announcement formatting and scheduling information weakened spam indicators. |
| 5 | RingtoneKing shortcode message | Extremely short text provided insufficient contextual information for reliable classification. |
| 6 | Adult image promotion | Conversational sentence structure reduced the visibility of promotional intent. |
| 7 | Premium-rate adult service advertisement | Uncommon phrases and phone-number patterns were not sufficiently recognized by the model. |
| 8 | Informal adult promotional message | Slang, abbreviations, and conversational expressions created vocabulary-related challenges. |
| 9 | Hotel invitation with premium-rate contact information | Personal conversational wording masked important promotional and billing indicators. |
| 10 | Repeated adult service advertisement | Similar promotional templates and uncommon vocabulary were not adequately represented in training data. |

### Key Observations

1. The model struggled with informal language, spelling variations, and uncommon vocabulary.
2. Short messages provided limited textual information for reliable classification.
3. Promotional messages sometimes resembled legitimate personal notifications.
4. TF-IDF primarily captures word and phrase frequency rather than deeper contextual meaning.
5. Class imbalance and limited representation of certain spam patterns may contribute to False Negative predictions.

### Conclusion

The error analysis highlights the limitations of traditional TF-IDF-based text classification when handling unusual promotional language, short messages, slang, and context-dependent expressions.

Future improvements may include text normalization, additional representative training examples, class-weight adjustment, and contextual NLP techniques.