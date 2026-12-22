# Day 5 – California Housing Price Prediction API

### Veridant AI Solution Private Limited | AI/ML Internship

## 1. Project Overview

This project converts the trained Machine Learning model developed on Day 4 into a deployable prediction service.

It integrates FastAPI for model serving, Pydantic for input validation, Pytest for automated testing, and Streamlit for an interactive user interface.

The application predicts California district-level median housing values using a trained Random Forest regression pipeline.

## 2. Project Objectives

- Develop a REST API using FastAPI.
- Load the trained Machine Learning model during application startup.
- Implement housing price prediction through a POST endpoint.
- Validate incoming data using Pydantic.
- Create automated API tests using Pytest.
- Develop an interactive Streamlit prediction interface.
- Maintain reproducible dependencies and documentation.

## 3. Project Structure

```text
day05_model_api/
│
├── app/
│   └── main.py
│
├── tests/
│   └── test_api.py
│
├── docs/
│   ├── streamlit_app.png
│   ├── swagger_prediction.png
│   └── pytest_results.png
│
├── streamlit_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

The trained model is stored separately in the repository root as `housing_model.joblib`.

## 4. Technologies Used

- Python
- FastAPI
- Uvicorn
- Scikit-learn
- Pandas
- NumPy
- Joblib
- Pydantic
- Pytest
- HTTPX
- Streamlit

## 5. API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/health` | Checks API and model status |
| POST | `/predict` | Predicts median housing price |
| GET | `/docs` | Interactive Swagger API documentation |

### Health Check Response

```json
{
  "status": "ok",
  "model_loaded": true
}
```

### Prediction Request Example

```json
{
  "MedInc": 8.3252,
  "HouseAge": 41,
  "AveRooms": 6.9841,
  "AveBedrms": 1.0238,
  "Population": 322,
  "AveOccup": 2.5556,
  "Latitude": 37.88,
  "Longitude": -122.23
}
```

### Prediction Response Example

```json
{
  "predicted_price": 418938.29,
  "currency": "USD"
}
```

The API performs feature engineering before generating predictions. The predicted target value is converted into USD by multiplying it by 100,000.

## 6. Installation and Setup

Clone the repository:

```bash
git clone https://github.com/OmPrakashKumar18/veridantai-aiml-internship.git
```

Navigate to the project directory:

```bash
cd veridantai-aiml-internship/day05_model_api
```

Create a virtual environment:

```bash
python -m venv .venv
```

Install dependencies:

```bash
.venv\Scripts\activate
```

```bash
pip install -r requirements.txt
```

## 7. Model Regeneration

The trained model file is excluded from Git because of its large size.

To regenerate the model:

1. Open `day04_housing_regression.ipynb` from the repository root.
2. Execute the notebook cells in sequence.
3. Complete model training and evaluation.
4. Execute the model serialization section.
5. Verify that `housing_model.joblib` is generated successfully in the repository root.

The regenerated model is required before starting the prediction API.

## 8. Running the FastAPI Server

From the `day05_model_api` directory, execute:

```bash
uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Open Swagger documentation:

```text
http://127.0.0.1:8000/docs
```

Health endpoint:

```text
http://127.0.0.1:8000/health
```

## 9. Running Automated Tests

Execute:

```bash
pytest tests/test_api.py -v
```

### Test Cases

| Test Case | Expected Result |
|---|---|
| Health Check | 200 OK |
| Valid Prediction | 200 OK |
| Missing Required Field | 422 |
| Negative Input Value | 422 |

All four automated test cases passed successfully.

## 10. Running the Streamlit Application

Open a separate terminal in the `day05_model_api` directory.

Execute:

```bash
streamlit run streamlit_app.py
```

The application provides an interactive interface for entering housing features and obtaining price predictions.

The FastAPI server must remain running while using Streamlit.

## 11. Screenshots

### Streamlit Prediction Interface

![Streamlit Prediction](docs/streamlit_app.png)

### Swagger API Prediction

![Swagger Prediction](docs/swagger_prediction.png)

### Automated Testing Results

![Pytest Results](docs/pytest_results.png)

## 12. Model Performance Reference

The Day 4 Tuned Random Forest model achieved:

- Cross-validation R²: 82.59%
- Test R²: 80.76%
- Test RMSE: 0.5021

## 13. Reproducibility and Version Control

- Dependencies are pinned in `requirements.txt`.
- Virtual environments and Python cache files are excluded using `.gitignore`.
- Large trained model files are not committed to Git.
- The training notebook provides the model regeneration workflow.
- Git commits are maintained separately for API development, testing, and UI/documentation.

## 14. Conclusion

Successfully developed an end-to-end Machine Learning prediction service by integrating a trained regression pipeline with FastAPI, automated testing, and Streamlit.

The project demonstrates model deployment fundamentals, REST API development, input validation, automated testing, interactive prediction, and reproducible development practices.

**Project:** California Housing Price Prediction API

**Organization:** Veridant AI Solution Private Limited

**Role:** AI & Machine Learning Intern