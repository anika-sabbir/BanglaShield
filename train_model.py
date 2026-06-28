import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
import pickle
import json

df = pd.read_csv("data/bangla_clean.csv")

X = df['clean_text']
y = df['hate']

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

tfidf = TfidfVectorizer(max_features=5000)
X_train_tfidf = tfidf.fit_transform(X_train)
X_test_tfidf = tfidf.transform(X_test)

models = {
    "Naive Bayes": MultinomialNB(),
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Linear SVM": LinearSVC(max_iter=1000)
}

results = {}
best_model = None
best_accuracy = 0
best_name = ""

for name, clf in models.items():
    clf.fit(X_train_tfidf, y_train)
    y_pred = clf.predict(X_test_tfidf)
    acc = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred, output_dict=True)
    cm = confusion_matrix(y_test, y_pred).tolist()

    results[name] = {
        "accuracy": round(acc * 100, 2),
        "precision": round(report['weighted avg']['precision'] * 100, 2),
        "recall": round(report['weighted avg']['recall'] * 100, 2),
        "f1_score": round(report['weighted avg']['f1-score'] * 100, 2),
        "confusion_matrix": cm
    }

    print(f"\n{name}:")
    print(f"  Accuracy:  {round(acc * 100, 2)}%")
    print(f"  Precision: {round(report['weighted avg']['precision'] * 100, 2)}%")
    print(f"  Recall:    {round(report['weighted avg']['recall'] * 100, 2)}%")
    print(f"  F1 Score:  {round(report['weighted avg']['f1-score'] * 100, 2)}%")
    print(f"  Confusion Matrix: {cm}")

    if acc > best_accuracy:
        best_accuracy = acc
        best_model = clf
        best_name = name

print(f"\nBest Model: {best_name} with {round(best_accuracy * 100, 2)}% accuracy!")

metrics = results[best_name]
metrics["model_name"] = best_name

with open("models/metrics.json", "w") as f:
    json.dump(metrics, f)

with open("models/comparison.json", "w") as f:
    json.dump(results, f)

pickle.dump(best_model, open("models/model.pkl", "wb"))
pickle.dump(tfidf, open("models/tfidf.pkl", "wb"))

print("Best model saved!")