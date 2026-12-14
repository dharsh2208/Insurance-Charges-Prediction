
import streamlit as st
import requests

# Page configuration
st.set_page_config(
    page_title="Insurance Charges Predictor",
    page_icon="🏥",
    layout="centered"
)

# Title
st.title("🏥 Insurance Charges Prediction")

st.write(
    "Enter your details to estimate your medical insurance charges."
)

st.divider()

# User inputs
age = st.number_input(
    "Age",
    min_value=18,
    max_value=100,
    value=25
)

sex = st.selectbox(
    "Gender",
    ["female", "male"]
)

bmi = st.number_input(
    "BMI",
    min_value=10.0,
    max_value=60.0,
    value=22.5
)

children = st.number_input(
    "Number of Children",
    min_value=0,
    max_value=10,
    value=1
)

smoker = st.selectbox(
    "Smoking Status",
    ["no", "yes"]
)

region = st.selectbox(
    "Region",
    ["southwest", "southeast",
     "northwest", "northeast"]
)

st.divider()

# Prediction button
if st.button("Predict Insurance Charges"):

    input_data = {
        "age": age,
        "sex": sex,
        "bmi": bmi,
        "children": children,
        "smoker": smoker,
        "region": region
    }

    try:
        response = requests.post(
            "http://127.0.0.1:8000/predict",
            json=input_data,
            timeout=10
        )

        if response.status_code == 200:

            result = response.json()

            st.success("Prediction completed!")

            st.metric(
                "Predicted Insurance Charges",
                f"{result['predicted_charges']:,.2f}"
            )

        else:
            st.error("Prediction failed!")

    except requests.exceptions.RequestException:
        st.error(
            "Cannot connect to FastAPI. "
            "Please check whether the backend is running."
        )
