from urllib.parse import urlparse
from datetime import datetime
import pandas as pd
import language_tool_python
import re 

# Example suspicious domains
SUSPICIOUS_DOMAINS = {
    "gmail.com",
    "yahoo.com",
    "outlook.com",
    "hotmail.com",
    "proton.me"
}
GOOD_KEYWORDS = [
    "python", "java", "sql", "internship", "training",
    "machine learning", "communication", "teamwork",
    "experience", "responsibilities", "requirements",
    "benefits", "projects"
]
SUSPICIOUS_KEYWORDS = [
    "earn money fast",
    "guaranteed income",
    "registration fee",
    "pay first",
    "investment",
    "work from home without skills",
    "quick money",
    "100% guaranteed"
]


def analyze_description(description):
    text = description.lower()
    

    tool = language_tool_python.LanguageTool("en-US")

    errors = tool.check(text)

    grammatical_errors = len(errors)

    # ----------------------------
    # 2. Vague Description Score
    # ----------------------------
    vague_words = [
        "easy",
        "simple",
        "unlimited",
        "great opportunity",
        "anyone can do",
        "no experience",
        "work anytime",
        "flexible work"
    ]

    vague_description_score = sum(word in text for word in vague_words)

    # ----------------------------
    # 3. Urgency Score
    # ----------------------------
    urgency_words = [
        "urgent",
        "apply now",
        "limited seats",
        "hiring immediately",
        "today only",
        "join immediately",
        "act fast",
        "last chance"
    ]

    urgency_score = sum(word in text for word in urgency_words)

    # ----------------------------
    # 4. Keyword Spam Score
    # ----------------------------
    words = re.findall(r"\w+", text)

    total_words = len(words)

    if total_words == 0:
        keyword_spam_score = 0
    else:
        from collections import Counter

        counts = Counter(words)

        repeated = sum(
            count - 3
            for count in counts.values()
            if count > 3
        )

        keyword_spam_score = repeated

    # ----------------------------
    # 5. Emotional Manipulation
    # ----------------------------
    emotional_words = [
        "life changing",
        "dream job",
        "don't miss",
        "once in a lifetime",
        "financial freedom",
        "be your own boss",
        "become rich",
        "guaranteed success"
    ]

    emotional_manipulation_score = sum(
        phrase in text for phrase in emotional_words
    )

    # ----------------------------
    # 6. Phishing Language
    # ----------------------------
    phishing_words = [
        "pay fee",
        "registration fee",
        "security deposit",
        "bank account",
        "aadhaar",
        "otp",
        "password",
        "upi",
        "credit card",
        "processing fee"
    ]

    phishing_language_score = sum(
        phrase in text for phrase in phishing_words
    )

    # ----------------------------
    # 7. Trust Signal Score
    # ----------------------------
    trust_words = [
        "responsibilities",
        "requirements",
        "qualifications",
        "benefits",
        "company profile",
        "internship duration",
        "skills required",
        "training",
        "mentor",
        "certificate"
    ]

    trust_signal_score = sum(
        phrase in text for phrase in trust_words
    )

    return {
        "grammatical_errors": grammatical_errors,
        "vague_description_score": vague_description_score,
        "urgency_score": urgency_score,
        "keyword_spam_score": keyword_spam_score,
        "emotional_manipulation_score": emotional_manipulation_score,
        "phishing_language_score": phishing_language_score,
        "trust_signal_score": trust_signal_score,
    }

def create_features(data):
    """
    data : InternshipInput (Pydantic model)

    Returns:
        dict containing exactly the features used during training.
    """

    # -------------------------
    # Posting Date Features
    # -------------------------
 

    # -------------------------
    # Website Features
    # -------------------------
    website_available = int(
    data.website is not None and data.website.strip() != ""
                   )

    # Placeholder
    # Replace this with actual WHOIS lookup if you implement it.
    domain_age_months = 0

    # -------------------------
    # Recruiter Email Features
    # -------------------------
    email_domain = data.recruiter_email.split("@")[1].lower()

    if email_domain in SUSPICIOUS_DOMAINS:
        recruiter_email_type = "Personal"
        suspicious_email_domain = 1
    else:
        recruiter_email_type = "Company"
        suspicious_email_domain = 0

    # -------------------------
    # Job Description Features
    # -------------------------
    job_description_length = len(data.job_description.split())

    # Placeholders (replace with NLP models later)
    score=analyze_description(data.job_description)
    grammatical_errors = score['grammatical_errors']
    vague_description_score = score["vague_description_score"]
    urgency_score = score["urgency_score"]
    keyword_spam_score = score["keyword_spam_score"]
    emotional_manipulation_score = score["emotional_manipulation_score"]
    phishing_language_score = score["phishing_language_score"]
    trust_signal_score = score['trust_signal_score']

    # -------------------------
    # Salary Features
    # -------------------------
    unrealistic_salary_flag = int(data.stipend > 100000)

    # -------------------------
    # Payment Feature
    # -------------------------
    payment_required = int(data.registration_fee > 0)

    # -------------------------
    # Final Feature Dictionary
    # -------------------------
    features = {

        # Numerical
        "posting_date": data.posting_date,
        "company_age": data.company_age,
        "domain_age_months": domain_age_months,
        "stipend": data.stipend,
        "job_description_length": job_description_length,
        "grammatical_errors": grammatical_errors,
        "vague_description_score": vague_description_score,
        "urgency_score": urgency_score,
        "keyword_spam_score": keyword_spam_score,
        "recruiter_experience_years": data.Recruiter_Experience,
        "recruiter_response_time_hours": data.Response_Time,
        "emotional_manipulation_score": emotional_manipulation_score,
        "phishing_language_score": phishing_language_score,
        "trust_signal_score": trust_signal_score,


        # Categorical
        "employment_type": data.employment_type,
        "work_mode": data.work_mode,
        "industry": data.industry,
        "location": data.location,
        "company_size": data.company_size,
        "recruiter_email_type": recruiter_email_type,

        # Binary
        "linkedin_presence": int(data.linkedin_presence),
        "website_available": website_available,
        "verification_status": int(data.verification_status),
        "unrealistic_salary_flag": unrealistic_salary_flag,
        "payment_required": payment_required,
        "registration_fee": int(data.registration_fee>0 ),
        "fake_certificate_offer": int(data.Fake_Certificate),
        "suspicious_email_domain": suspicious_email_domain,
        "social_media_presence": int(data.social_media_presence),
    }

    return pd.DataFrame([features])