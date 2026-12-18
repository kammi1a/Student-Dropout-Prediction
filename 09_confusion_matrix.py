import pandas as pd
import sqlite3
import joblib
import matplotlib.pyplot as plt

from sklearn.model_selection import train_test_split
from sklearn.metrics import ConfusionMatrixDisplay
from sklearn.metrics import classification_report

conn = sqlite3.connect("database/students.db")

df = pd.read_sql_query("""
SELECT s.age, s.admission_grade,
       a.grade, a.approved, a.enrolled,
       o.target
FROM students s
JOIN academic_performance a
ON s.student_id = a.student_id
JOIN student_outcomes o
ON s.student_id = o.student_id
WHERE a.semester = 1
""", conn)

conn.close()

df = df[df["target"] != "Enrolled"]

df["target"] = df["target"].map({
    "Graduate": 0,
    "Dropout": 1
})

X = df.drop(columns=["target"])
y = df["target"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

model = joblib.load("models/logistic.pkl")

predictions = model.predict(X_test)

print(classification_report(
    y_test,
    predictions,
    target_names=["Graduate", "Dropout"]
))

ConfusionMatrixDisplay.from_predictions(
    y_test,
    predictions,
    display_labels=["Graduate", "Dropout"],
    cmap="Blues"
)

plt.title("Logistic Regression Confusion Matrix")
plt.tight_layout()
plt.savefig("charts/confusion_matrix.png", dpi=300)
plt.show()