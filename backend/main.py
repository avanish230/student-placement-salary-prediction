from fastapi import FastAPI
import joblib
import os
from pydantic import BaseModel, Field
import pandas as pd
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)
class StudentData(BaseModel):
    gender: str = Field(pattern="^(M|F)$")
    ssc_b: str = Field(pattern="^(Others|Central)$")
    ssc_p: float = Field(ge=0, le=100)
    hsc_b: str = Field(pattern="^(Others|Central)$")
    hsc_p: float = Field(ge=0, le=100)
    hsc_s: str = Field(pattern="^(Commerce|Science|Arts)$")
    degree_t: str = Field(pattern="^(Sci&Tech|Comm&Mgmt|Others)$")
    degree_p: float = Field(ge=0, le=100)
    workex: str = Field(pattern="^(Yes|No)$")
    etest_p: float = Field(ge=0, le=100)
    specialisation: str = Field(pattern="^(Mkt&HR|Mkt&Fin)$")
    mba_p: float = Field(ge=0, le=100)
    

@app.post("/predict-placement")
def predict_placement(student: StudentData):
    student_data = pd.DataFrame([student.dict()])
    prediction = placement_model.predict(student_data)

    return {
        "placement_prediction": prediction[0],
        "message": "Student is eligible for placement"
        if prediction[0] == "Placed"
        else "Student is not placed"
    }

@app.post("/predict-salary")
def predict_salary(student: StudentData):
    student_data = pd.DataFrame([student.dict()])
    prediction = salary_model.predict(student_data)

    return {
        "predicted_salary": round(float(prediction[0]), 2),
        "currency": "INR",
        "message": "Estimated salary based on student details"
    }
        
model_path = os.path.join(
    os.path.dirname(os.path.abspath(__file__)),
    "models"
)

placement_model = joblib.load(
    os.path.join(model_path, "placement_model.pkl")
)

salary_model = joblib.load(
    os.path.join(model_path, "salary_model.pkl")
)

@app.get("/")
def home():
    return {"message": "Student Placement Prediction API is running"}

@app.get("/test-model")
def test_model():
    return {
        "placement_model": "Loaded successfully",
        "salary_model": "Loaded successfully"
    }