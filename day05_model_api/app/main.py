# =====================================================
# Day 05 - California Housing Price Prediction API
# Veridant AI Solution Private Limited
# =====================================================

from pathlib import Path
from contextlib import asynccontextmanager
import logging

import joblib
import pandas as pd

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, ConfigDict, Field


# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


# =====================================================
# 1. Model Configuration
# =====================================================

MODEL_PATH = (
    Path(__file__).resolve().parents[2] / "housing_model.joblib"
)


# =====================================================
# 2. Input Validation
# =====================================================

class HousingInput(BaseModel):

    model_config = ConfigDict(extra="forbid")

    MedInc: float = Field(ge=0, le=20)
    HouseAge: float = Field(ge=1, le=100)
    AveRooms: float = Field(gt=0, le=200)
    AveBedrms: float = Field(gt=0, le=50)
    Population: float = Field(ge=1, le=100000)
    AveOccup: float = Field(gt=0, le=2000)
    Latitude: float = Field(ge=32, le=42)
    Longitude: float = Field(ge=-125, le=-113)


# =====================================================
# 3. Load Model at Startup
# =====================================================

@asynccontextmanager
async def lifespan(app: FastAPI):

    app.state.model = None

    try:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(
                f"Model file not found: {MODEL_PATH}"
            )

        app.state.model = joblib.load(MODEL_PATH)

        logger.info("Housing model loaded successfully.")

    except Exception:
        logger.exception("Model loading failed.")

    yield

    app.state.model = None
    logger.info("Application shutdown completed.")


# =====================================================
# 4. Create FastAPI Application
# =====================================================

app = FastAPI(
    title="California Housing Price Prediction API",
    description="Housing price prediction using the Day 4 tuned Random Forest model.",
    version="1.0.0",
    lifespan=lifespan
)


# =====================================================
# 5. Health Check Endpoint
# =====================================================

@app.get("/health")
def health_check():

    return {
        "status": "ok",
        "model_loaded": app.state.model is not None
    }


# =====================================================
# 6. Prediction Endpoint
# =====================================================

@app.post("/predict")
def predict_price(data: HousingInput):

    model = app.state.model

    if model is None:
        raise HTTPException(
            status_code=503,
            detail="Housing prediction model is not available."
        )

    try:

        # Convert input into DataFrame
        input_df = pd.DataFrame([data.model_dump()])

        # Feature Engineering (Same as Day 4)
        input_df["rooms_per_person"] = (
            input_df["AveRooms"] / input_df["AveOccup"]
        )

        input_df["bedrooms_ratio"] = (
            input_df["AveBedrms"] / input_df["AveRooms"]
        )

        input_df["estimated_households"] = (
            input_df["Population"] / input_df["AveOccup"]
        )

        # Maintain the original Day 4 feature order
        input_df = input_df[
            [
                "MedInc",
                "HouseAge",
                "AveRooms",
                "AveBedrms",
                "Population",
                "AveOccup",
                "Latitude",
                "Longitude",
                "rooms_per_person",
                "bedrooms_ratio",
                "estimated_households"
            ]
        ]

        # Generate prediction
        prediction = float(model.predict(input_df)[0])

        # Convert target units into USD
        predicted_price = prediction * 100000

        return {
            "predicted_price": round(predicted_price, 2),
            "currency": "USD"
        }

    except Exception:
        logger.exception("Prediction failed.")

        raise HTTPException(
            status_code=500,
            detail="An internal error occurred during prediction."
        )