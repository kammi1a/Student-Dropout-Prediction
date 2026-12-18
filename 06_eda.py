import pandas as pd
import matplotlib.pyplot as plt
import sqlite3

conn = sqlite3.connect("database/students.db")

df = pd.read_sql_query("""
SELECT s.*, a.grade, a.approved, a.enrolled, o.target
FROM students s
JOIN academic_performance a
ON s.student_id = a.student_id
JOIN student_outcomes o
ON s.student_id = o.student_id
WHERE a.semester = 1
""", conn)

conn.close()

print(df.describe())

# Chart 1: Student outcomes
df["target"].value_counts().plot(kind="bar")

plt.title("Student Outcomes")
plt.xlabel("Status")
plt.ylabel("Number of Students")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/student_outcomes.png")
plt.show()

# Chart 2: Average grade by outcome
df.groupby("target")["grade"].mean().plot(kind="bar")

plt.title("Average Grade by Outcome")
plt.xlabel("Status")
plt.ylabel("Average Grade")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/average_grade.png")
plt.show()

# Chart 3: Age distribution
df["age"].plot(kind="hist", bins=20)

plt.title("Student Age Distribution")
plt.xlabel("Age")
plt.ylabel("Number of Students")
plt.tight_layout()
plt.savefig("charts/age_distribution.png")
plt.show()

# Chart 4: Scholarship and dropout rate
df["dropout"] = (df["target"] == "Dropout").astype(int)

df.groupby("scholarship")["dropout"].mean().plot(kind="bar")

plt.title("Dropout Rate by Scholarship")
plt.xlabel("Scholarship: 0 = No, 1 = Yes")
plt.ylabel("Dropout Rate")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/scholarship.png")
plt.show()

# Chart 5: Debt and dropout rate
df.groupby("debtor")["dropout"].mean().plot(kind="bar")

plt.title("Dropout Rate by Debt Status")
plt.xlabel("Debt: 0 = No, 1 = Yes")
plt.ylabel("Dropout Rate")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("charts/debt.png")
plt.show()

print("All charts saved successfully!")