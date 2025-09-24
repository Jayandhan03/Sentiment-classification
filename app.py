from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

# ----------------------------
# Load model, vectorizer, label encoder
# ----------------------------
lr_model = joblib.load("email_classifier_lr.pkl")
vectorizer = joblib.load("tfidf_vectorizer.pkl")
le = joblib.load("label_encoder.pkl")

# ----------------------------
# FastAPI setup
# ----------------------------
app = FastAPI(title="Email Reply Classifier")

class Email(BaseModel):
    text: str

@app.post("/predict")
def predict_email(email: Email):
    text_clean = email.text.lower()
    text_clean = ''.join(c for c in text_clean if c.isalnum() or c.isspace())
    X_vec = vectorizer.transform([text_clean])
    probs = lr_model.predict_proba(X_vec)[0]
    pred_idx = np.argmax(probs)
    label = le.inverse_transform([pred_idx])[0]
    confidence = float(probs[pred_idx])
    return {"label": label, "confidence": round(confidence, 2)}

