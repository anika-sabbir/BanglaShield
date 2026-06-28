🛡️ BanglaShield

Machine Learning-Based Bangla Hate Speech & Cyberbullying Detection System

---

📄 Abstract

BanglaShield is a machine learning-based web application for detecting hate speech and cyberbullying in Bangla text. The system uses TF-IDF feature extraction and supervised machine learning algorithms to classify Bangla text in real time. It provides confidence scores, model evaluation metrics, prediction history, and a REST API for automated text analysis. The project demonstrates the practical application of Natural Language Processing (NLP) and Machine Learning techniques for Bangla language content moderation.

---

✨ Features

- Real-time Bangla hate speech detection
- Cyberbullying classification
- Confidence score for each prediction
- Processing time display
- Model comparison (Naive Bayes, Logistic Regression, Linear SVM)
- Evaluation metrics dashboard
- Confusion matrix visualization
- Prediction history with timestamps
- REST API for text analysis
- SQLite database integration

---

📊 Dataset

- Source: Bengali Hate Speech Dataset (Kaggle)
- Original Samples: 30,000
- Samples After Cleaning: 29,929
- Columns: "sentence", "hate", "category"

Categories

- Crime
- Entertainment
- Sports
- Religion
- Politics
- Celebrity
- Meme / TikTok

---

🔬 Methodology

1. Data Collection
2. Data Cleaning
3. Text Preprocessing
4. TF-IDF Feature Extraction (5000 Features)
5. Model Training
6. Model Evaluation
7. Best Model Selection
8. Flask Web Application Deployment

---

🛠️ Technologies Used

Layer| Technology
Programming Language| Python 3
Backend| Flask
Machine Learning| Scikit-learn
Feature Extraction| TF-IDF Vectorizer
Database| SQLite
Frontend| HTML, CSS, JavaScript
Deployment| Render

---

📈 Experimental Results

Model Comparison

Model| Accuracy| Precision| Recall| F1 Score
Naive Bayes| 72.99%| 74.24%| 72.99%| 68.14%
Logistic Regression| 74.97%| 74.21%| 74.97%| 73.02%
Linear SVM| 74.02%| 72.93%| 74.02%| 72.40%

Best Performing Model

Logistic Regression

Metric| Value
Accuracy| 74.97%
Precision| 74.21%
Recall| 74.97%
F1 Score| 73.02%

---

📊 Confusion Matrix

| Predicted Normal| Predicted Hate
Actual Normal| 3641| 358
Actual Hate| 1140| 847

---

🌐 Live Demo

https://banglashield.onrender.com

---

🚀 Installation

Clone the repository:

git clone https://github.com/anika-sabbir/BanglaShield.git

Navigate to the project directory:

cd BanglaShield

Install the required packages:

pip install -r requirements.txt

Train the model:

python train_model.py

Run the application:

python app.py

Open your browser:

http://127.0.0.1:5000

---

📁 Project Structure

BanglaShield/
├── app.py
├── clean_data.py
├── database.py
├── load_data.py
├── train_model.py
├── Procfile
├── requirements.txt
├── README.md
├── .gitignore
├── data/
│   ├── bangla_hate.csv
│   └── bangla_clean.csv
├── models/
│   ├── model.pkl
│   ├── tfidf.pkl
│   ├── metrics.json
│   └── comparison.json
├── static/
│   ├── style.css
│   └── script.js
└── templates/
    ├── index.html
    └── dashboard.html

---

🚧 Future Work

- Improve classification performance using BanglaBERT.
- Support Banglish (Romanized Bangla).
- Implement Explainable AI (SHAP/LIME).
- Extend to multi-class hate speech classification.
- Deploy using Docker and cloud infrastructure.





