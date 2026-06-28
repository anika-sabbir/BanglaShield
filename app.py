from flask import Flask, request, jsonify, render_template
import pickle
import re
import time
import json
from database import init_db, save_prediction, get_all_predictions, get_stats

app = Flask(__name__)

init_db()

model = pickle.load(open("models/model.pkl", "rb"))
tfidf = pickle.load(open("models/tfidf.pkl", "rb"))

def clean_text(text):
    text = re.sub(r'http\S+', '', text)
    text = re.sub(r'@\w+', '', text)
    text = re.sub(r'[^\u0980-\u09FF\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/predict", methods=["POST"])
def predict():
    start_time = time.time()

    data = request.get_json()
    text = data.get("text", "")
    cleaned = clean_text(text)
    text_tfidf = tfidf.transform([cleaned])
    prediction = model.predict(text_tfidf)[0]
    confidence = model.predict_proba(text_tfidf)[0].max()

    if prediction == 1:
        result = "Hate Speech"
    else:
        result = "Normal"

    processing_time = round((time.time() - start_time) * 1000, 2)

    save_prediction(text, result, round(float(confidence) * 100, 2))

    return jsonify({
        "result": result,
        "confidence": round(float(confidence) * 100, 2),
        "text": text,
        "model": "Logistic Regression + TF-IDF",
        "processing_time": processing_time
    })

@app.route("/dashboard")
def dashboard():
    predictions = get_all_predictions()
    stats = get_stats()
    with open("models/metrics.json", "r") as f:
        metrics = json.load(f)
    with open("models/comparison.json", "r") as f:
        comparison = json.load(f)
    return render_template("dashboard.html", 
        predictions=predictions, 
        stats=stats, 
        metrics=metrics,
        comparison=comparison)

@app.route("/history")
def history():
    predictions = get_all_predictions()
    return jsonify(predictions)

@app.route("/metrics")
def metrics():
    with open("models/metrics.json", "r") as f:
        data = json.load(f)
    return jsonify(data)

if __name__ == "__main__":
    app.run(debug=True)