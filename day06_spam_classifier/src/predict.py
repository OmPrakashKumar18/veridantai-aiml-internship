"""
Day 6 - SMS Spam Classification
Prediction Module

Loads the trained TF-IDF + Linear SVM pipeline
and predicts whether an SMS is Spam or Ham.
"""

from pathlib import Path

import joblib


# --------------------------------------------------
# 1. Project Configuration
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[1]

MODEL_PATH = BASE_DIR / "models" / "spam_classifier.joblib"


# --------------------------------------------------
# 2. Load Trained Model
# --------------------------------------------------

def load_model(model_path=MODEL_PATH):

    if not model_path.exists():
        raise FileNotFoundError(
            f"Trained model not found: {model_path}"
        )

    return joblib.load(model_path)


# --------------------------------------------------
# 3. Predict SMS Message
# --------------------------------------------------

def predict_sms(message, model=None):

    if not isinstance(message, str):
        raise TypeError("Message must be a string.")

    message = message.strip()

    if not message:
        raise ValueError("Message cannot be empty.")

    if model is None:
        model = load_model()

    prediction = model.predict([message])[0]

    return {
        "message": message,
        "prediction": str(prediction)
    }


# --------------------------------------------------
# 4. Standalone Prediction
# --------------------------------------------------

def main():

    try:

        model = load_model()

        print("SMS Spam Prediction System")
        print("-" * 40)
        print("Model loaded successfully!")
        print("Enter 'exit' to stop.")

        while True:

            message = input("\nEnter SMS message: ")

            if message.strip().lower() == "exit":
                print("Prediction session ended.")
                break

            try:

                result = predict_sms(message, model)

                print("Prediction:", result["prediction"])

            except ValueError as error:

                print("Error:", error)

    except FileNotFoundError as error:

        print("Error:", error)


# --------------------------------------------------
# 5. Script Entry Point
# --------------------------------------------------

if __name__ == "__main__":

    main()