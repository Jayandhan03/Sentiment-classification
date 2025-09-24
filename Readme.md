# Email Reply Classifier

A lightweight NLP pipeline and FastAPI service to classify email replies as **positive**, **negative**, or **neutral**. This project demonstrates the full ML workflow: preprocessing, model training (Logistic Regression, LightGBM, DistilBERT), evaluation, and deployment via API.

---

## 🧩 Part A – ML/NLP Pipeline (Core Task)

The pipeline covers:

1. **Data Loading & Preprocessing**
   - Load CSV dataset of email replies
   - Clean text (lowercasing, removing punctuation)
   - Handle missing values
   - Normalize labels (`positive`, `negative`, `neutral`)

2. **Model Training**
   - Baseline models: Logistic Regression & LightGBM
   - Transformer model: DistilBERT (`distilbert-base-uncased`) fine-tuned on the dataset

3. **Evaluation**
   - Metrics: Accuracy + F1-score
   - Results:

   | Model                 | Accuracy | Notes |
   |----------------------|---------|-------|
   | Logistic Regression   | 1.0     | Lightweight, perfect accuracy, ideal for deployment |
   | LightGBM              | 0.995   | Slightly lower, more complex |
   | DistilBERT            | 1.0     | Heavy, slower inference, overkill for small dataset |

   **Production choice:** Logistic Regression — fast, accurate, and easy to maintain.

---

## 🧩 Part B – Deployment Task (API)

The best model (Logistic Regression) is deployed via **FastAPI**.

### 1. Run API locally

**Step 1: Create virtual environment**
```bash
python -m venv ismy
Step 2: Activate venv

Windows:

bash
Copy code
ismy\Scripts\activate
Linux/macOS:

bash
Copy code
source ismy/bin/activate
Step 3: Install dependencies

bash
Copy code
pip install -r requirements.txt
Step 4: Start FastAPI server

bash
Copy code
uvicorn app:app --reload
2. /predict Endpoint
Request

Method: POST

URL: http://127.0.0.1:8000/predict

Body (JSON):

json
Copy code
{
  "text": "Looking forward to the demo!"
}
Response

json
Copy code
{
  "label": "positive",
  "confidence": 0.81
}
🧩 Part C – Short Answers
See answers.md for reasoning questions regarding:

Improving the model with limited labeled data

Ensuring safe and unbiased outputs

Designing LLM prompts for personalized cold email openers

## 📦 Project Structure

D:.
| .gitignore
| answers.md # Part-C Reasoning questions 
| app.py # FastAPI deployment
| Email_classification_DistilBert.ipynb # DistilBERT training and evaluation
| Email_Logistic_Regression.ipynb # Logistic Regression training and evaluation
| email_classifier_lr.pkl # Trained Logistic Regression model
| label_encoder.pkl # Label encoder
| tfidf_vectorizer.pkl # Saved TF-IDF vectorizer
| reply_classification_dataset.csv # Sample dataset
| requirements.txt # Dependencies
| Readme.md # This file
| test.py # Script to test API
| folder_structure.txt # Folder structure listing

yaml
Copy code

---

### ✅ Notes
- **Logistic Regression** is used in production due to its simplicity, speed, and perfect accuracy on this dataset.  
- `test.py` can be used to test API predictions programmatically.  
- All Jupyter notebooks (`Email_Logistic_Regression.ipynb`) contain the respective model training, evaluation, and results.