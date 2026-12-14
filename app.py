
from fastapi import FastAPI
from pydantic import BaseModel
import pandas as pd
import joblib

# 1. Create FastAPI application
app = FastAPI(title="Insurance Charges Prediction")

# 2. Load your saved Joblib model
saved_data = joblib.load("insurance_model.pkl")

model = saved_data["model"]
feature_columns = saved_data["features"]


# 3. Define input features
class InsuranceInput(BaseModel):
    age: int
    sex: str
    bmi: float
    children: int
    smoker: str
    region: str


# 4. Home API
@app.get("/")
def home():
    return {
        "message": "Insurance Prediction API is running!"
    }


# 5. Prediction API
@app.post("/predict")
def predict(data: InsuranceInput):

    # Convert user input into DataFrame
    input_data = pd.DataFrame([{
        "age": data.age,
        "sex": data.sex,
        "bmi": data.bmi,
        "children": data.children,
        "smoker": data.smoker,
        "region": data.region
    }])

    # Apply One-Hot Encoding
    input_data = pd.get_dummies(
        input_data,
        columns=["sex", "smoker", "region"],
        dtype=int
    )

    # Match training features
    input_data = input_data.reindex(
        columns=feature_columns,
        fill_value=0
    )

    # Predict insurance charges
    prediction = model.predict(input_data)

    return {
        "predicted_charges": round(float(prediction[0]), 2)
    }
