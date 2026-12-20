
import streamlit as st
import pandas as pd
import sqlite3
import joblib

st.set_page_config(
    page_title="Student Success Analytics",
    layout="wide"
)

st.title("Student Success Analytics System")

# Load data
conn = sqlite3.connect("database/students.db")

df = pd.read_sql_query("""
SELECT s.*, o.target
FROM students s
JOIN student_outcomes o
ON s.student_id = o.student_id
""", conn)

conn.close()

# Load model
model = joblib.load("models/logistic.pkl")

# Navigation
page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Data Analysis",
        "Model Comparison",
        "Risk Prediction"
    ]
)

# Overview page
if page == "Overview":

    st.header("Student Overview")

    total = len(df)
    graduates = len(df[df["target"] == "Graduate"])
    dropouts = len(df[df["target"] == "Dropout"])
    enrolled = len(df[df["target"] == "Enrolled"])

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Students", total)
    col2.metric("Graduates", graduates)
    col3.metric("Dropouts", dropouts)
    col4.metric("Enrolled", enrolled)

    st.metric(
        "Dropout Rate",
        f"{dropouts / total * 100:.2f}%"
    )

    st.subheader("Student Outcomes")

    st.bar_chart(df["target"].value_counts())

    st.subheader("Student Data")

    st.dataframe(df)

# Data analysis page
elif page == "Data Analysis":

    st.header("Exploratory Data Analysis")

    col1, col2 = st.columns(2)

    col1.image("charts/average_grade.png")
    col2.image("charts/age_distribution.png")

    col3, col4 = st.columns(2)

    col3.image("charts/scholarship.png")
    col4.image("charts/debt.png")

# Model comparison page
elif page == "Model Comparison":

    st.header("Machine Learning Results")

    results = pd.read_csv("models/results.csv")

    st.dataframe(results)

    st.image("charts/model_comparison.png")

    st.subheader("Confusion Matrix")

    st.image("charts/confusion_matrix.png")

    st.write(
        "The confusion matrix shows correct "
        "and incorrect model predictions."
    )

    st.success("Selected model: Logistic Regression")

    st.write(
        "Logistic Regression achieved the highest "
        "Accuracy, Recall and F1-score."
    )

# Prediction page
elif page == "Risk Prediction":

    st.header("Student Dropout Risk Prediction")

    age = st.number_input(
        "Student age",
        min_value=17,
        max_value=70,
        value=20
    )

    admission_grade = st.number_input(
        "Admission grade (0-200)",
        min_value=0.0,
        max_value=200.0,
        value=120.0
    )

    grade = st.number_input(
        "First semester average grade (0-20)",
        min_value=0.0,
        max_value=20.0,
        value=12.0
    )

    enrolled = st.number_input(
        "Enrolled courses",
        min_value=0,
        max_value=30,
        value=6
    )

    approved = st.number_input(
        "Approved courses",
        min_value=0,
        max_value=enrolled,
        value=min(4, enrolled)
    )

    if st.button("Predict Risk"):

        student = pd.DataFrame({
            "age": [age],
            "admission_grade": [admission_grade],
            "grade": [grade],
            "approved": [approved],
            "enrolled": [enrolled]
        })

        prediction = model.predict(student)[0]

        probability = model.predict_proba(student)[0][1]

        st.metric(
            "Estimated Dropout Risk",
            f"{probability * 100:.2f}%"
        )

        st.progress(float(probability))

        if prediction == 1:
            st.warning("High dropout risk")
            st.write("Academic support is recommended.")
        else:
            st.success("Lower dropout risk")

        st.caption(
            "This prediction is for educational support, "
            "not automatic academic decisions."
        )
