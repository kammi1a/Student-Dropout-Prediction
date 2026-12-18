# Student Dropout Risk Prediction and Academic Performance Analytics System

## Project Overview

This project analyzes student academic performance and predicts the risk of student dropout using machine learning. The main goal is to help educational institutions identify students who may need additional academic support.

## Dataset

The dataset was collected from the UCI Machine Learning Repository.

Source: https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success

The original dataset contains 4,424 students and 36 features.

Student outcomes:

- Graduate: 2,209
- Dropout: 1,421
- Enrolled: 794

## Technologies

- Python
- Pandas
- NumPy
- SQLite
- Matplotlib
- Scikit-learn
- Streamlit
- Joblib
- Git

## Database

The SQLite database contains three related tables:

- students — general student information
- academic_performance — academic results for each semester
- student_outcomes — student status

## Data Analysis

The project analyzes student outcomes, average grades, age distribution, scholarships and debt status.

## Machine Learning

Three models were compared:

- Dummy Classifier (Baseline)
- Logistic Regression
- Random Forest

Students with the Enrolled status were excluded from model training because their final outcomes are unknown.

Only first-semester academic results and selected student information were used for prediction.

The dataset was divided into 80% training data and 20% testing data.

## Results

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Baseline | 60.88% | 0% | 0% | 0% |
| Logistic Regression | 85.95% | 82.97% | 80.63% | 81.79% |
| Random Forest | 85.67% | 83.33% | 79.23% | 81.23% |

Logistic Regression was selected because it achieved the highest accuracy, recall and F1-score.

## Application

The Streamlit application contains four sections:

- Student Overview
- Data Analysis
- Model Comparison
- Risk Prediction

## How to Run

Install the required libraries:

`pip install -r requirements.txt`

Run the Python scripts from 01_data_collection.py to 08_model_evaluation.py in numerical order.

Start the application:

`python -m streamlit run app.py`

## Limitations

The dataset represents a specific educational context. The model may produce different results at other universities.

Predictions should be used for academic support and not for automatic decisions about students.

## Conclusion

The project demonstrates how data storage, data analysis and machine learning can be combined to identify students who may need additional support.