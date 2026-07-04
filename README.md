# Internship Fraud Detection System

An AI-powered Internship Fraud Detection System that analyzes internship postings and predicts whether a job listing is **Legitimate** or **Fraudulent** using Machine Learning, NLP-based feature engineering, and FastAPI.

---

DATA_SET_LINK="https://www.kaggle.com/datasets/aiexplorer77/internship-scam-detection-dataset/code"

## Features

- Detect fraudulent internship postings
- NLP-based job description analysis
- Recruiter email verification
- Suspicious website detection
- Salary anomaly detection
- Registration fee detection
- Fake certificate offer detection
- FastAPI REST API
- Interactive web interface
- Docker support
- Feature engineering pipeline
- CatBoost Machine Learning model

---

## Tech Stack

### Backend
- FastAPI
- Python
- Uvicorn

### Machine Learning
- CatBoost
- Scikit-learn
- Pandas
- NumPy

### NLP
- Keyword Analysis
- Trust Signal Detection
- Phishing Language Detection
- Spam Detection
- Urgency Detection

### Frontend
- HTML
- CSS
- JavaScript

### DevOps
- Docker
- Docker Compose
- GitHub

---

## Project Structure

```
fraud_model/
│
├── app.py
├── feature_engineering.py
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── README.md
│
├── models/
│   ├── model.pkl
│   └── preprocessor.pkl
│
├── static/
│   ├── style.css
│   └── script.js
│
├── templates/
│   └── index.html
│
└── data/
```

---

## Features Used

### Company Features
- Company Age
- Company Size
- Website Availability
- Domain Age

### Recruiter Features
- Recruiter Experience
- Response Time
- Recruiter Email Type
- Suspicious Email Domain

### Job Description Features
- Job Description Length
- Grammar Score
- Vague Description Score
- Keyword Spam Score
- Urgency Score
- Emotional Manipulation Score
- Phishing Language Score
- Trust Signal Score

### Salary Features
- Stipend
- Unrealistic Salary Flag

### Security Features
- Registration Fee
- Payment Required
- LinkedIn Presence
- Verification Status
- Social Media Presence
- Fake Certificate Offer

---

## Model

Algorithm:

- CatBoost Classifier

Feature Engineering:

- Custom Feature Transformer
- Numerical & Categorical Encoding
- NLP-based Feature Extraction

---

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/internship-fraud-detection.git

cd internship-fraud-detection
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run FastAPI

```bash
uvicorn app:app --reload
```

Open

```
http://127.0.0.1:8000
```

Swagger API

```
http://127.0.0.1:8000/docs
```

---

## Docker

Build the image

```bash
docker build -t internship-fraud-api .
```

Run the container

```bash
docker run -p 8000:8000 internship-fraud-api
```

Or use Docker Compose

```bash
docker compose up --build
```

---

## API Endpoint

### Predict Internship Fraud

```
POST /predict
```

Example Request

```json
{
  "posting_date":"2026-07-02",
  "employment_type":"Internship",
  "work_mode":"Remote",
  "industry":"IT",
  "location":"Hyderabad",
  "company_size":"50-100",
  "company_age":4,
  "website":"https://company.com",
  "recruiter_email":"hr@company.com",
  "job_description":"Python internship with mentorship and training.",
  "stipend":25000,
  "registration_fee":0,
  "linkedin_presence":true,
  "verification_status":true,
  "social_media_presence":true,
  "Recruiter_Experience":5,
  "Response_Time":24,
  "Fake_Certificate":false
}
```

Response

```json
{
  "prediction":"Legitimate"
}
```

---

## Future Improvements

- WHOIS Domain Age Lookup
- Grammar Checking using LanguageTool
- Sentence Transformer Embeddings
- Explainable AI (SHAP)
- Model Monitoring
- Cloud Deployment
- CI/CD Pipeline

---

## Author

Shaik Junail

---

## License

This project is licensed under the MIT License.