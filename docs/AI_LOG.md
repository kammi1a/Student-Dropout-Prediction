# AI Usage Log

## Project: Student Dropout Risk Prediction and Academic Performance Analytics System

**AI Tool:** ChatGPT

## 1. AI Assistance

During this project, we used ChatGPT to help us understand the tasks, write simple Python code, create the database, train machine learning models, and solve technical problems.

| Task | Question to AI | How we used the answer |
|---|---|---|
| Project planning | What topic and dataset can we use? | We selected student dropout prediction and the UCI dataset. |
| Data cleaning | How can we clean the dataset using pandas? | We used pandas to check missing values, duplicates, and column names. |
| Database | How can we store student data in SQLite? | We created three related tables and SQL queries. |
| Machine learning | Which simple classification models can we use? | We trained a baseline model, Logistic Regression, and Random Forest. |
| Evaluation | How can we compare the models? | We used accuracy, precision, recall, F1-score, and a confusion matrix. |
| Dashboard | How can we display our results? | We created a Streamlit application. |
| GitHub | How can we upload our project? | We used Git commands and checked the remote repository. |

## 2. AI Mistakes and Corrections

### Mistake 1 — Incorrect working directory

The AI provided a script for the confusion matrix but did not clearly explain where to create the file. The script could not connect to the SQLite database because it was placed inside the models folder.

**Correction:** We moved the script to the main project folder.

### Mistake 2 — Git repository location

The AI initially suggested Git commands without checking the repository location. Git detected files outside the project folder.

**Correction:** We checked the repository location using `git rev-parse --show-toplevel` and configured Git inside the project folder.

### Mistake 3 — Virtual environment in Git

The AI did not check the Git ignore settings early enough. This caused problems with the virtual environment appearing in Git.

**Correction:** We created a correct `.gitignore` file and checked that `.venv` was not included in the history of the submitted branch.

## 3. Our Decisions

We selected Logistic Regression as our final model because it achieved better accuracy, recall, and F1-score than Random Forest in our experiment.

We used only first-semester academic information for prediction, together with age and admission grade, because we wanted to identify students at risk earlier.

We also kept the code simple so that we could understand and explain each part of the project.

## 4. Conclusion

AI helped us save time and understand technical problems. However, some answers required corrections. We checked the program outputs and model results instead of accepting every AI suggestion automatically.