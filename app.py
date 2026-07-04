from pydantic import BaseModel, EmailStr, HttpUrl
from typing import Optional
from fastapi import FastAPI, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request
import joblib
from utils import create_features

from sklearn.base import BaseEstimator, TransformerMixin
import pandas as pd
from transformer import DateFeatureExtractor


from fastapi.staticfiles import StaticFiles

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
class InternshipInput(BaseModel):
    posting_date: str
    employment_type: str
    work_mode: str
    industry: str
    location: str
    company_size: str
    company_age: int

    website: Optional[HttpUrl] = None
    recruiter_email: EmailStr

    job_description: str

    stipend: float
    Recruiter_Experience: float
    Response_Time:float
    registration_fee: float

    linkedin_presence: bool
    social_media_presence: bool
    verification_status: bool
    Fake_Certificate:bool

templates=Jinja2Templates(directory="templates")
pipeline=joblib.load('fraud_model.pkl')


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )
from fastapi import Body

@app.post("/predict")
def predict(data: InternshipInput = Body(...)):
    features = create_features(data)

    pred = pipeline.predict(features)[0]
    prob = pipeline.predict_proba(features)[0][1]

    return {
        "Prediction": "Fraudulent Internship" if pred == 1 else "Legitimate Internship",
        "Fraud Probability": round(prob * 100, 2)
    }