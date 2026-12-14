
# Insurance Charges Prediction

## Project Overview
A Machine Learning project that predicts individual medical insurance charges based on personal and lifestyle information.

## Technologies Used
- Python
- Pandas and NumPy
- Scikit-learn
- XGBoost
- Joblib
- FastAPI
- Streamlit

## Machine Learning Model
XGBoost Regressor

## Features
- Data preprocessing
- Exploratory Data Analysis
- Model training and evaluation
- Model serialization using Joblib
- REST API development using FastAPI
- Interactive frontend using Streamlit
- Real-time insurance charge prediction

## Project Architecture
Jupyter Notebook → XGBoost → Joblib → FastAPI → Streamlit

## How to Run

1. Install dependencies:

   pip install -r requirements.txt

2. Start FastAPI:

   python -m uvicorn app:app --reload

3. Start Streamlit in another terminal:

   python -m streamlit run frontend.py

4. Open http://localhost:8501

## Author
Dharshini S
