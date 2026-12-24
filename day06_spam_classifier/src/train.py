"""
Day 6 - SMS Spam Classification
Model Training Pipeline

TF-IDF + Machine Learning Model Training,
Evaluation and Model Serialization.
"""

import csv
from pathlib import Path

import joblib
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.feature_extraction.text import TfidfVectorizer

from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.svm import LinearSVC

from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score
)


# --------------------------------------------------
# 1. Project Configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "SMSSpamCollection"

MODEL_DIR = BASE_DIR / "models"

MODEL_PATH = MODEL_DIR / "spam_classifier.joblib"


# --------------------------------------------------
# 2. Load Dataset
# --------------------------------------------------

def load_dataset():

    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}"
        )

    df = pd.read_csv(
        DATA_PATH,
        sep="\t",
        header=None,
        names=["label", "message"],
        encoding="utf-8",
        quoting=csv.QUOTE_NONE,
        engine="python"
    )

    print("Dataset loaded successfully!")
    print("Original Dataset Shape:", df.shape)

    return df


# --------------------------------------------------
# 3. Create TF-IDF Pipeline
# --------------------------------------------------

def create_pipeline(classifier):

    return Pipeline([
        (
            "tfidf",
            TfidfVectorizer(
                lowercase=True,
                strip_accents="unicode",
                ngram_range=(1, 2),
                min_df=2,
                sublinear_tf=True
            )
        ),
        ("classifier", classifier)
    ])


# --------------------------------------------------
# 4. Main Training Process
# --------------------------------------------------

def train_model():

    df = load_dataset()

    # Remove duplicate records
    df_model = df.drop_duplicates(
        subset=["label", "message"]
    ).copy()

    X = df_model["message"].astype(str)
    y = df_model["label"].astype(str)

    print("\nDataset Preparation")
    print("-" * 45)

    print("Original Records:", len(df))
    print("Records After Deduplication:", len(df_model))
    print("Removed Duplicates:", len(df) - len(df_model))

    # Train-test split
    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.20,
        random_state=42,
        stratify=y
    )

    print("\nTraining Samples:", len(X_train))
    print("Testing Samples:", len(X_test))

    # Define ML pipelines
    pipelines = {

        "Naive Bayes": create_pipeline(
            MultinomialNB()
        ),

        "Logistic Regression": create_pipeline(
            LogisticRegression(max_iter=2000)
        ),

        "Linear SVM": create_pipeline(
            LinearSVC(random_state=42)
        )
    }

    # Train and evaluate models
    results = []

    for model_name, pipeline in pipelines.items():

        print(f"\nTraining: {model_name}")

        pipeline.fit(X_train, y_train)

        y_pred = pipeline.predict(X_test)

        results.append({

            "Model": model_name,

            "Accuracy (%)": accuracy_score(
                y_test, y_pred
            ) * 100,

            "Precision (%)": precision_score(
                y_test,
                y_pred,
                pos_label="spam",
                zero_division=0
            ) * 100,

            "Recall (%)": recall_score(
                y_test,
                y_pred,
                pos_label="spam",
                zero_division=0
            ) * 100,

            "F1-Score (%)": f1_score(
                y_test,
                y_pred,
                pos_label="spam",
                zero_division=0
            ) * 100
        })

    # Display comparison
    summary = pd.DataFrame(results)

    summary = summary.round(2)

    summary = summary.sort_values(
        by="F1-Score (%)",
        ascending=False
    ).reset_index(drop=True)

    print("\nMODEL PERFORMANCE COMPARISON")
    print("-" * 60)

    print(summary.to_string(index=False))

    # Keep the previously selected Linear SVM model
    best_model_name = "Linear SVM"

    best_model = pipelines[best_model_name]

    # Save trained pipeline
    MODEL_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    joblib.dump(best_model, MODEL_PATH)

    print("\nModel saved successfully!")
    print("Selected Model:", best_model_name)
    print("Model Location:", MODEL_PATH)
    print("File Size:", MODEL_PATH.stat().st_size, "bytes")


# --------------------------------------------------
# 5. Script Entry Point
# --------------------------------------------------

if __name__ == "__main__":

    train_model()