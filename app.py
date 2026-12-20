
import streamlit as st
import pandas as pd
import sqlite3
import joblib

st.set_page_config(
    page_title="Student Success Analytics",
    page_icon="🎓",
    layout="wide"
)

# Website design
st.markdown("""
<style>
[data-testid="stWidgetLabel"] p {
    color: #1E293B !important;
    font-size: 16px !important;
    font-weight: 600 !important;
}

[data-testid="stNumberInput"] input {
    background-color: #FFFFFF !important;
    color: #1E293B !important;
}

[data-testid="stHeader"] {
    background-color: #F0F2FA !important;
}
.stApp {
    background: #F0F2FA;
    color: #1E293B;
}

.block-container {
    padding-top: 2rem;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #172554, #4338CA);
}

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span,
[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] label {
    color: white !important;
}

.banner {
    background: linear-gradient(120deg, #2563EB, #7C3AED);
    padding: 30px;
    border-radius: 18px;
    margin-bottom: 25px;
    color: white;
}

.banner h1 {
    color: white;
    margin: 0;
    font-size: 32px;
}

.banner p {
    color: #E0E7FF;
    margin-top: 8px;
}

.stat-card {
    padding: 22px;
    border-radius: 16px;
    color: white;
    min-height: 135px;
    box-shadow: 0 5px 15px #00000015;
}

.stat-card h2 {
    color: white;
    font-size: 34px;
    margin: 0;
}

.stat-card p {
    color: white;
    font-size: 15px;
    margin-bottom: 8px;
}

[data-testid="stMetric"] {
    background: white;
    padding: 20px;
    border-radius: 14px;
    border: 1px solid #E2E8F0;
}

.stButton > button {
    background: linear-gradient(90deg, #2563EB, #7C3AED);
    color: white;
    border: none;
    border-radius: 12px;
    min-height: 48px;
    font-weight: bold;
}

.stButton > button:hover {
    color: white;
    background: #4338CA;
}

h2, h3 {
    color: #1E293B;
}

</style>
""", unsafe_allow_html=True)


# Page banner
def banner(title, description):

    st.markdown(f"""
    <div class="banner">
        <h1>{title}</h1>
        <p>{description}</p>
    </div>
    """, unsafe_allow_html=True)


# Colored statistics card
def card(title, value, color):

    st.markdown(f"""
    <div class="stat-card" style="background:{color}">
        <p>{title}</p>
        <h2>{value}</h2>
    </div>
    """, unsafe_allow_html=True)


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
st.sidebar.title("🎓 Student Success")

st.sidebar.caption("Academic Analytics Platform")

st.sidebar.divider()

page = st.sidebar.radio(
    "Navigation",
    [
        "Overview",
        "Data Analysis",
        "Model Comparison",
        "Risk Prediction"
    ],
    format_func=lambda name: {
        "Overview": "📊 Overview",
        "Data Analysis": "📈 Data Analysis",
        "Model Comparison": "🤖 Model Comparison",
        "Risk Prediction": "🎯 Risk Prediction"
    }[name]
)

st.sidebar.divider()

st.sidebar.write("Data Mining & Storage")
st.sidebar.caption("Final Project 2026")


# Overview page
if page == "Overview":

    banner(
        "Student Success Dashboard",
        "Explore student performance and academic outcomes."
    )

    total = len(df)
    graduates = len(df[df["target"] == "Graduate"])
    dropouts = len(df[df["target"] == "Dropout"])
    enrolled = len(df[df["target"] == "Enrolled"])

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        card("👥 Total Students", total, "#2563EB")

    with col2:
        card("🎓 Graduates", graduates, "#059669")

    with col3:
        card("⚠ Dropouts", dropouts, "#E11D48")

    with col4:
        card("📚 Enrolled", enrolled, "#7C3AED")

    st.write("")

    col1, col2 = st.columns([2, 1])

    with col1:

        with st.container(border=True):

            st.subheader("Student Outcomes")

            outcomes = df["target"].value_counts()

            st.bar_chart(
                outcomes,
                color="#6366F1"
            )

    with col2:

        with st.container(border=True):

            st.subheader("Dropout Rate")

            rate = dropouts / total

            st.metric(
                "Overall dropout rate",
                f"{rate * 100:.2f}%"
            )

            st.progress(float(rate))

            st.write(
                "Percentage of students who "
                "did not complete their studies."
            )

    st.subheader("Student Records")

    selected = st.selectbox(
        "Filter by outcome",
        ["All", "Graduate", "Dropout", "Enrolled"]
    )

    if selected == "All":
        filtered = df
    else:
        filtered = df[df["target"] == selected]

    st.caption(f"Showing {len(filtered)} students")

    st.dataframe(filtered, hide_index=True)


# Data analysis page
elif page == "Data Analysis":

    banner(
        "Exploratory Data Analysis",
        "Discover patterns in student academic performance."
    )

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.subheader("📚 Academic Performance")
            st.image("charts/average_grade.png")

    with col2:

        with st.container(border=True):

            st.subheader("👥 Age Distribution")
            st.image("charts/age_distribution.png")

    col3, col4 = st.columns(2)

    with col3:

        with st.container(border=True):

            st.subheader("🎓 Scholarship Analysis")
            st.image("charts/scholarship.png")

    with col4:

        with st.container(border=True):

            st.subheader("💳 Financial Status")
            st.image("charts/debt.png")

    st.info(
        "These charts show relationships between "
        "student characteristics and academic outcomes."
    )


# Model comparison page
elif page == "Model Comparison":

    banner(
        "Machine Learning Results",
        "Compare model performance and prediction quality."
    )

    results = pd.read_csv("models/results.csv")

    logistic = results[
        results["Model"] == "Logistic Regression"
    ].iloc[0]

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        card(
            "Accuracy",
            f'{logistic["Accuracy"] * 100:.2f}%',
            "#2563EB"
        )

    with col2:
        card(
            "Precision",
            f'{logistic["Precision"] * 100:.2f}%',
            "#059669"
        )

    with col3:
        card(
            "Recall",
            f'{logistic["Recall"] * 100:.2f}%',
            "#D97706"
        )

    with col4:
        card(
            "F1-score",
            f'{logistic["F1"] * 100:.2f}%',
            "#7C3AED"
        )

    st.write("")

    st.success("Selected model: Logistic Regression")

    col1, col2 = st.columns(2)

    with col1:

        with st.container(border=True):

            st.subheader("Model Comparison")
            st.image("charts/model_comparison.png")

    with col2:

        with st.container(border=True):

            st.subheader("Confusion Matrix")
            st.image("charts/confusion_matrix.png")

    st.subheader("Detailed Results")

    st.dataframe(results, hide_index=True)

    st.info(
        "Logistic Regression achieved the highest "
        "Accuracy, Recall and F1-score."
    )


# Prediction page
elif page == "Risk Prediction":

    banner(
        "Student Risk Assessment",
        "Estimate dropout risk using student information."
    )

    left, right = st.columns(2)

    with left:

        with st.container(border=True):

            st.subheader("📝 Student Information")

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

            grade = st.slider(
                "First semester average grade",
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

            if enrolled == 0:

                approved = 0
                st.caption("Approved courses: 0")

            else:

                approved = st.number_input(
                    "Approved courses",
                    min_value=0,
                    max_value=enrolled,
                    value=min(4, enrolled)
                )

            predict = st.button(
                "🎯 Analyze Dropout Risk",
                use_container_width=True
            )

    with right:

        with st.container(border=True):

            st.subheader("📊 Prediction Result")

            if predict:

                student = pd.DataFrame({
                    "age": [age],
                    "admission_grade": [admission_grade],
                    "grade": [grade],
                    "approved": [approved],
                    "enrolled": [enrolled]
                })

                prediction = model.predict(student)[0]

                probability = model.predict_proba(
                    student
                )[0][1]

                if prediction == 1:

                    card(
                        "High Dropout Risk",
                        f"{probability * 100:.2f}%",
                        "#E11D48"
                    )

                    st.warning(
                        "Academic support is recommended."
                    )

                else:

                    card(
                        "Lower Dropout Risk",
                        f"{probability * 100:.2f}%",
                        "#059669"
                    )

                    st.success(
                        "The student has a lower "
                        "predicted dropout risk."
                    )

                st.progress(float(probability))

            else:

                st.info(
                    "Enter student information and "
                    "click Analyze Dropout Risk."
                )

            st.caption(
                "This prediction is for educational support, "
                "not automatic academic decisions."
            )


# Footer
st.divider()

st.caption(
    "Student Success Analytics | "
    "Data Mining and Storage | 2026"
)
