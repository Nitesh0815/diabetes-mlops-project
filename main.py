from fastapi import FastAPI
import pickle
import numpy as np
from pydantic import BaseModel

# 1. Initialize FastAPI app
app = FastAPI()

# 2. Load the artifacts you created in Phase 1
model = pickle.load(open('diabetes_model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

# 3. Define the input data format (matching diabetes.csv columns)
class PatientData(BaseModel):
    Pregnancies: float
    Glucose: float
    BloodPressure: float
    SkinThickness: float
    Insulin: float
    BMI: float
    DiabetesPedigreeFunction: float
    Age: float

@app.get("/")
def home():
    return {"message": "Diabetes Prediction API is Running"}

@app.post("/predict")
def predict_diabetes(data: PatientData):
    # Convert input data to array
    input_data = [[data.Pregnancies, data.Glucose, data.BloodPressure, 
                    data.SkinThickness, data.Insulin, data.BMI, 
                    data.DiabetesPedigreeFunction, data.Age]]
    
    # Scale and Predict
    scaled_data = scaler.transform(input_data)
    prediction = model.predict(scaled_data)
    
    result = "Diabetic" if prediction[0] == 1 else "Non-Diabetic"
    return {"prediction": result}