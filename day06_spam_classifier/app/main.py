"""
Day 6 - SMS Spam Classification API

FastAPI application using a trained Linear SVM model
with TF-IDF text vectorization.
"""

from pathlib import Path

import joblib

from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator


# --------------------------------------------------
# 1. Load Trained Machine Learning Model
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

MODEL_PATH = BASE_DIR / "models" / "spam_classifier.joblib"

if not MODEL_PATH.exists():
    raise FileNotFoundError(
        f"Trained model not found at: {MODEL_PATH}"
    )

model = joblib.load(MODEL_PATH)


# --------------------------------------------------
# 2. Initialize FastAPI Application
# --------------------------------------------------

app = FastAPI(
    title="SMS Spam Classification API",
    description=(
        "An NLP-based SMS classification API using "
        "TF-IDF and Linear SVM."
    ),
    version="1.0.0"
)


# --------------------------------------------------
# 3. Request Schema
# --------------------------------------------------

class SMSRequest(BaseModel):

    message: str = Field(
        ...,
        min_length=1,
        description="SMS message to classify"
    )

    @field_validator("message")
    @classmethod
    def validate_message(cls, value):

        value = value.strip()

        if not value:
            raise ValueError("Message cannot be empty.")

        return value


# --------------------------------------------------
# 4. Root Endpoint
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "SMS Spam Classification API is running.",
        "model": "Linear SVM",
        "version": "1.0.0"
    }


# --------------------------------------------------
# 5. SMS Classification Endpoint
# --------------------------------------------------

@app.post("/classify")
def classify_sms(request: SMSRequest):

    message = request.message

    prediction = model.predict([message])[0]

    return {
        "message": message,
        "prediction": prediction,
        "model": "Linear SVM"
    }