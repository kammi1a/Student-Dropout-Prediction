import pandas as pd
import sqlite3
import joblib

from sklearn.model_selection import train_test_split
from sklearn.dummy import DummyClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score
from sklearn.metrics import precision_score
from sklearn.metrics import recall_score
from sklearn.metrics import f1_score

# Load data from database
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

# Remove students with unknown final outcome
df = df[df["target"] != "Enrolled"]

# Convert target to numbers
df["target"] = df["target"].map({
    "Graduate": 0,
    "Dropout": 1
})

# Features and target
X = df.drop(columns=["target"])
y = df["target"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42,
    stratify=y
)

print("Total students:", len(df))
print("Training size:", len(X_train))
print("Testing size:", len(X_test))

# Baseline
baseline = DummyClassifier(strategy="most_frequent")
baseline.fit(X_train, y_train)
baseline_pred = baseline.predict(X_test)

# Logistic Regression
logistic = LogisticRegression(max_iter=1000)
logistic.fit(X_train, y_train)
logistic_pred = logistic.predict(X_test)

# Random Forest
forest = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

forest.fit(X_train, y_train)
forest_pred = forest.predict(X_test)

# Compare models
results = pd.DataFrame({
    "Model": [
        "Baseline",
        "Logistic Regression",
        "Random Forest"
    ],
    "Accuracy": [
        accuracy_score(y_test, baseline_pred),
        accuracy_score(y_test, logistic_pred),
        accuracy_score(y_test, forest_pred)
    ],
    "Precision": [
        precision_score(y_test, baseline_pred, zero_division=0),
        precision_score(y_test, logistic_pred),
        precision_score(y_test, forest_pred)
    ],
    "Recall": [
        recall_score(y_test, baseline_pred),
        recall_score(y_test, logistic_pred),
        recall_score(y_test, forest_pred)
    ],
    "F1": [
        f1_score(y_test, baseline_pred),
        f1_score(y_test, logistic_pred),
        f1_score(y_test, forest_pred)
    ]
})

print("\nModel Results:")
print(results.round(4).to_string(index=False))

# Save models and results
joblib.dump(logistic, "models/logistic.pkl")
joblib.dump(forest, "models/random_forest.pkl")

results.to_csv("models/results.csv", index=False)

print("\nModels saved successfully!")