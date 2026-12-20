# Student Dropout Risk Prediction and Academic Performance Analytics System

**Course:** Introduction to Data Mining and Storage

**Project type:** Final Team Project

**Year:** 2026

## 1. Introduction

Student dropout is an important problem for universities. Some students leave their studies because of academic difficulties, financial problems, or other personal reasons.

The goal of our project is to analyze student data and develop a system that can identify students who may be at risk of dropping out.

Our system combines data analysis, database storage, machine learning, and an interactive dashboard.

## 2. Project Objectives

The main objectives of our project are:

- Collect and prepare a real dataset.
- Store student information in a relational database.
- Analyze academic performance and student outcomes.
- Train and compare classification models.
- Predict student dropout risk.
- Present the results through an interactive application.

## 3. Dataset

We used the Predict Students' Dropout and Academic Success dataset from the UCI Machine Learning Repository.

Source: https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success

The original dataset contains 4,424 student records, 36 features, and one target variable.

The target variable contains three categories:

| Student outcome | Number of students |
|---|---:|
| Graduate | 2,209 |
| Dropout | 1,421 |
| Enrolled | 794 |
| Total | 4,424 |

Approximately 32.12% of students in the dataset dropped out.

The dataset contains academic, demographic, and financial information.

## 4. Data Preparation

We used Python and pandas to prepare the dataset.

Our data preparation process included:

- Loading the original dataset.
- Checking missing values.
- Checking duplicate records.
- Checking data types.
- Standardizing column names.
- Adding a unique student ID.
- Saving the prepared dataset as a CSV file.

The original and cleaned datasets are stored separately.

## 5. Database Design

We used SQLite because it is lightweight and easy to integrate with Python.

Our database contains three related tables.

| Table | Description | Records |
|---|---|---:|
| students | General student information | 4,424 |
| academic_performance | Academic results for two semesters | 8,848 |
| student_outcomes | Final student status | 4,424 |

The student ID connects the three tables.

One student can have multiple academic performance records and one outcome record.

We also created a database schema to show the relationships between the tables.

The schema is available in `docs/database_schema.png`.

## 6. SQL Queries

We created SQL queries to retrieve and analyze information from the database.

The queries include:

- Total number of students.
- Number of students in each outcome category.
- Average academic grade by semester.
- Dropout cases by debtor status.
- Average first-semester grade by student outcome.

We used SELECT, JOIN, COUNT, AVG, GROUP BY, and WHERE statements.

These queries help us understand the data and prepare information for further analysis.

## 7. Exploratory Data Analysis

We used Matplotlib to visualize student information.

Our analysis includes:

- Distribution of student outcomes.
- Average academic grades.
- Student age distribution.
- Dropout rates by scholarship status.
- Dropout rates by debtor status.

These visualizations help us explore differences between student groups.

However, relationships in the data do not necessarily mean that one factor directly causes student dropout.

## 8. Machine Learning

Our machine learning task is binary classification.

The model predicts whether a student belongs to the Graduate or Dropout category.

We excluded the Enrolled category from model training because these students do not have a final outcome.

After this step, we had 3,630 student records.

### 8.1. Selected Features

We selected five input features:

- Age.
- Admission grade.
- First-semester average grade.
- Number of approved subjects.
- Number of enrolled subjects.

We did not use second-semester results because our goal is to identify dropout risk earlier.

### 8.2. Training and Testing

We divided the dataset into training and testing sets.

| Dataset | Records | Percentage |
|---|---:|---:|
| Training | 2,904 | 80% |
| Testing | 726 | 20% |

We used random_state=42 and stratification to preserve the class distribution.

### 8.3. Models

We trained three classification models:

**Dummy Classifier:** A baseline model that predicts the most common class.

**Logistic Regression:** A classification model that estimates the probability of an outcome.

**Random Forest:** A classification model that combines multiple decision trees.

## 9. Model Evaluation

We evaluated our models using accuracy, precision, recall, and F1-score.

| Model | Accuracy | Precision | Recall | F1-score |
|---|---:|---:|---:|---:|
| Baseline | 0.6088 | 0.0000 | 0.0000 | 0.0000 |
| Logistic Regression | 0.8595 | 0.8297 | 0.8063 | 0.8179 |
| Random Forest | 0.8567 | 0.8333 | 0.7923 | 0.8123 |

Logistic Regression achieved the highest accuracy, recall, and F1-score in our experiment.

Random Forest achieved slightly higher precision.

We selected Logistic Regression as our final model because identifying students at risk is important for our project.

The final model achieved an accuracy of 85.95%.

We also created a confusion matrix to visualize correct and incorrect predictions.

## 10. Interactive Dashboard

We developed an interactive application using Streamlit.

The application contains four main sections.

### Overview

Displays general information about the dataset and student outcomes.

### Data Analysis

Displays charts related to student information and academic performance.

### Model Comparison

Shows the evaluation metrics and confusion matrix.

### Risk Prediction

Allows users to enter student information and receive a dropout risk prediction.

The application uses the saved Logistic Regression model to calculate the estimated dropout probability.

The system is designed as a student support tool, not as an automatic decision-making system.

## 11. Technologies

We used the following technologies:

- Python
- Pandas
- NumPy
- SQLite
- SQL
- Matplotlib
- Scikit-learn
- Joblib
- Streamlit
- PyCharm
- Git and GitHub

## 12. Project Limitations

Our project has several limitations.

First, the dataset comes from one educational context. The model may produce different results at other universities.

Second, we used only five input features. Other personal, academic, and financial factors may also affect student dropout.

Third, the Enrolled category was excluded from model training.

Fourth, we used the same testing set to compare models and select the final model. An additional independent evaluation would provide stronger evidence.

Finally, the predicted probability is an estimate and should not be treated as a guaranteed outcome.

## 13. Future Improvements

In the future, we could improve the system by:

- Collecting data from different universities.
- Adding more relevant features.
- Testing additional machine learning models.
- Evaluating the model on new student data.
- Improving the dashboard.
- Adding recommendations for academic support.

## 14. AI Usage

We used ChatGPT to support project planning, programming, debugging, and documentation.

Some AI suggestions required corrections during development.

The detailed AI usage log is available in `docs/AI_LOG.md`.

## 15. Conclusion

In this project, we developed a student dropout prediction and academic performance analytics system.

We collected a real dataset, prepared the data, created a relational database, performed exploratory data analysis, and trained three classification models.

Logistic Regression achieved the best overall results in our experiment, with an accuracy of 85.95% and an F1-score of 81.79%.

We also developed an interactive Streamlit application that allows users to explore the data and estimate student dropout risk.

This project demonstrates how data mining and machine learning can support educational institutions in identifying students who may need additional academic support.

## 16. References

1. UCI Machine Learning Repository. Predict Students' Dropout and Academic Success.
https://archive.ics.uci.edu/dataset/697/predict+students+dropout+and+academic+success

2. Scikit-learn Documentation.
https://scikit-learn.org/

3. Pandas Documentation.
https://pandas.pydata.org/docs/

4. SQLite Documentation.
https://www.sqlite.org/docs.html

5. Streamlit Documentation.
https://docs.streamlit.io/