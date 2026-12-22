# =====================================================
# Day 05 - Housing Price Prediction Streamlit UI
# Veridant AI Solution Private Limited
# =====================================================

import requests
import streamlit as st


# =====================================================
# 1. Page Configuration
# =====================================================

st.set_page_config(
    page_title="California Housing Price Predictor",
    page_icon="🏡",
    layout="centered"
)


# =====================================================
# 2. Application Header
# =====================================================

st.title("🏡 California Housing Price Predictor")

st.markdown(
    """
    ### AI/ML Internship Project | Veridant AI Solution

    Enter the housing and demographic details below
    to estimate the median house value using a trained
    Machine Learning model.
    """
)

st.divider()


# =====================================================
# 3. API Configuration
# =====================================================

API_URL = "http://127.0.0.1:8000/predict"


# =====================================================
# 4. Housing Input Form
# =====================================================

with st.form("housing_prediction_form"):

    st.subheader("Enter Housing Details")

    col1, col2 = st.columns(2)

    with col1:

        med_inc = st.number_input(
            "Median Income",
            min_value=0.0,
            max_value=20.0,
            value=8.3252,
            step=0.1
        )

        house_age = st.number_input(
            "House Age",
            min_value=1.0,
            max_value=100.0,
            value=41.0,
            step=1.0
        )

        ave_rooms = st.number_input(
            "Average Rooms",
            min_value=0.01,
            max_value=200.0,
            value=6.9841,
            step=0.1
        )

        ave_bedrms = st.number_input(
            "Average Bedrooms",
            min_value=0.01,
            max_value=50.0,
            value=1.0238,
            step=0.1
        )

    with col2:

        population = st.number_input(
            "Population",
            min_value=1.0,
            max_value=100000.0,
            value=322.0,
            step=1.0
        )

        ave_occup = st.number_input(
            "Average Occupancy",
            min_value=0.01,
            max_value=2000.0,
            value=2.5556,
            step=0.1
        )

        latitude = st.number_input(
            "Latitude",
            min_value=32.0,
            max_value=42.0,
            value=37.88,
            step=0.01
        )

        longitude = st.number_input(
            "Longitude",
            min_value=-125.0,
            max_value=-113.0,
            value=-122.23,
            step=0.01
        )

    st.divider()

    predict_button = st.form_submit_button(
        "Predict Housing Price",
        use_container_width=True
    )


# =====================================================
# 5. Prediction Request
# =====================================================

if predict_button:

    input_data = {
        "MedInc": med_inc,
        "HouseAge": house_age,
        "AveRooms": ave_rooms,
        "AveBedrms": ave_bedrms,
        "Population": population,
        "AveOccup": ave_occup,
        "Latitude": latitude,
        "Longitude": longitude
    }

    try:

        with st.spinner("Generating housing price prediction..."):

            response = requests.post(
                API_URL,
                json=input_data,
                timeout=60
            )

        if response.status_code == 200:

            result = response.json()

            st.success("Prediction generated successfully!")

            st.subheader("Predicted Housing Price")

            st.metric(
                label="Estimated Median House Value",
                value=f"${result['predicted_price']:,.2f}"
            )

            st.caption(
                "Prediction generated using the Day 4 trained "
                "Random Forest regression pipeline."
            )

        else:

            st.error(
                f"Prediction failed: {response.status_code}"
            )

            st.json(response.json())

    except requests.exceptions.ConnectionError:

        st.error(
            "Cannot connect to the prediction API. "
            "Please make sure the FastAPI server is running."
        )

    except requests.exceptions.RequestException as error:

        st.error(f"API request error: {error}")


# =====================================================
# 6. Footer
# =====================================================

st.divider()

st.caption(
    "Developed as part of the AI/ML Internship "
    "| Veridant AI Solution Private Limited"
)