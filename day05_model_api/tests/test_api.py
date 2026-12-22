# =====================================================
# Day 05 - FastAPI Automated Testing
# Veridant AI Solution Private Limited
# =====================================================

import math
import pytest

from fastapi.testclient import TestClient
from app.main import app


# =====================================================
# 1. Sample Valid Input
# =====================================================

VALID_INPUT = {
    "MedInc": 8.3252,
    "HouseAge": 41,
    "AveRooms": 6.9841,
    "AveBedrms": 1.0238,
    "Population": 322,
    "AveOccup": 2.5556,
    "Latitude": 37.88,
    "Longitude": -122.23
}


# =====================================================
# 2. Test Client Fixture
# =====================================================

@pytest.fixture(scope="module")
def client():

    with TestClient(app) as test_client:
        yield test_client


# =====================================================
# 3. Health Check Test
# =====================================================

def test_health_check(client):

    response = client.get("/health")

    assert response.status_code == 200

    assert response.json() == {
        "status": "ok",
        "model_loaded": True
    }


# =====================================================
# 4. Valid Prediction Test
# =====================================================

def test_valid_prediction(client):

    response = client.post(
        "/predict",
        json=VALID_INPUT
    )

    assert response.status_code == 200

    result = response.json()

    assert isinstance(result["predicted_price"], (int, float))

    assert math.isfinite(result["predicted_price"])

    assert result["predicted_price"] > 0

    assert result["currency"] == "USD"


# =====================================================
# 5. Missing Field Validation Test
# =====================================================

def test_missing_required_field(client):

    invalid_input = VALID_INPUT.copy()

    invalid_input.pop("Longitude")

    response = client.post(
        "/predict",
        json=invalid_input
    )

    assert response.status_code == 422


# =====================================================
# 6. Negative Value Validation Test
# =====================================================

def test_negative_value(client):

    invalid_input = VALID_INPUT.copy()

    invalid_input["AveRooms"] = -6.9841

    response = client.post(
        "/predict",
        json=invalid_input
    )

    assert response.status_code == 422