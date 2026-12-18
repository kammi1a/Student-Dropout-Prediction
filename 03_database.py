import pandas as pd
import sqlite3

df = pd.read_csv("data/students_clean.csv")

# Connect to database
conn = sqlite3.connect("database/students.db")
conn.execute("PRAGMA foreign_keys = ON")

# Create students table
conn.execute("""
CREATE TABLE IF NOT EXISTS students (
    student_id INTEGER PRIMARY KEY,
    age INTEGER,
    gender INTEGER,
    course INTEGER,
    scholarship INTEGER,
    debtor INTEGER,
    tuition_paid INTEGER,
    admission_grade REAL
)
""")

# Create academic performance table
conn.execute("""
CREATE TABLE IF NOT EXISTS academic_performance (
    performance_id INTEGER PRIMARY KEY,
    student_id INTEGER,
    semester INTEGER,
    enrolled INTEGER,
    approved INTEGER,
    grade REAL,
    evaluations INTEGER,
    credited INTEGER,
    without_evaluations INTEGER,
    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
)
""")

# Create outcomes table
conn.execute("""
CREATE TABLE IF NOT EXISTS student_outcomes (
    student_id INTEGER PRIMARY KEY,
    target TEXT,
    FOREIGN KEY (student_id)
        REFERENCES students(student_id)
)
""")

# Select student information
students = df[[
    "student_id",
    "age_at_enrollment",
    "gender",
    "course",
    "scholarship_holder",
    "debtor",
    "tuition_fees_up_to_date",
    "admission_grade"
]].copy()

students.columns = [
    "student_id", "age", "gender", "course",
    "scholarship", "debtor", "tuition_paid",
    "admission_grade"
]

# Select first semester data
sem1 = df[[
    "student_id",
    "curricular_units_1st_sem_(enrolled)",
    "curricular_units_1st_sem_(approved)",
    "curricular_units_1st_sem_(grade)",
    "curricular_units_1st_sem_(evaluations)",
    "curricular_units_1st_sem_(credited)",
    "curricular_units_1st_sem_(without_evaluations)"
]].copy()

sem1.columns = [
    "student_id", "enrolled", "approved",
    "grade", "evaluations", "credited",
    "without_evaluations"
]

sem1["semester"] = 1

# Select second semester data
sem2 = df[[
    "student_id",
    "curricular_units_2nd_sem_(enrolled)",
    "curricular_units_2nd_sem_(approved)",
    "curricular_units_2nd_sem_(grade)",
    "curricular_units_2nd_sem_(evaluations)",
    "curricular_units_2nd_sem_(credited)",
    "curricular_units_2nd_sem_(without_evaluations)"
]].copy()

sem2.columns = sem1.columns[:-1]
sem2["semester"] = 2

# Combine semesters
performance = pd.concat(
    [sem1, sem2], ignore_index=True
)

# Select student outcomes
outcomes = df[["student_id", "target"]]

# Clear old records
conn.execute("DELETE FROM academic_performance")
conn.execute("DELETE FROM student_outcomes")
conn.execute("DELETE FROM students")
conn.commit()

# Insert data
students.to_sql(
    "students", conn,
    if_exists="append", index=False
)

performance.to_sql(
    "academic_performance", conn,
    if_exists="append", index=False
)

outcomes.to_sql(
    "student_outcomes", conn,
    if_exists="append", index=False
)

print("Students:", len(students))
print("Academic records:", len(performance))
print("Student outcomes:", len(outcomes))

conn.close()

print("Database created successfully!")