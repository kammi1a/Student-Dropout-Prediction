import sqlite3
import pandas as pd

conn = sqlite3.connect("database/students.db")

# Query 1: Number of students
print("\n1. Total students")

query1 = """
SELECT COUNT(*) AS total_students
FROM students
"""

print(pd.read_sql_query(query1, conn))


# Query 2: Student outcomes
print("\n2. Student outcomes")

query2 = """
SELECT target, COUNT(*) AS total
FROM student_outcomes
GROUP BY target
"""

print(pd.read_sql_query(query2, conn))


# Query 3: Average grade by semester
print("\n3. Average grade by semester")

query3 = """
SELECT semester, ROUND(AVG(grade), 2) AS average_grade
FROM academic_performance
GROUP BY semester
"""

print(pd.read_sql_query(query3, conn))


# Query 4: Dropout students and debt
print("\n4. Dropout students by debt status")

query4 = """
SELECT s.debtor, COUNT(*) AS total
FROM students s
JOIN student_outcomes o
ON s.student_id = o.student_id
WHERE o.target = 'Dropout'
GROUP BY s.debtor
"""

print(pd.read_sql_query(query4, conn))


# Query 5: Average grade by outcome
print("\n5. First semester grade by outcome")

query5 = """
SELECT o.target, ROUND(AVG(a.grade), 2) AS average_grade
FROM academic_performance a
JOIN student_outcomes o
ON a.student_id = o.student_id
WHERE a.semester = 1
GROUP BY o.target
"""

print(pd.read_sql_query(query5, conn))

conn.close()