import matplotlib.pyplot as plt

fig, ax = plt.subplots(figsize=(12, 7))

ax.axis("off")

students = """STUDENTS

PK student_id
age
gender
course
scholarship
debtor
tuition_paid
admission_grade"""

performance = """ACADEMIC_PERFORMANCE

PK performance_id
FK student_id
semester
enrolled
approved
grade
evaluations
credited
without_evaluations"""

outcomes = """STUDENT_OUTCOMES

PK, FK student_id
target"""

ax.text(0.5, 0.95, students,
        ha="center", va="top",
        bbox=dict(facecolor="lightblue"))

ax.text(0.2, 0.45, performance,
        ha="center", va="top",
        bbox=dict(facecolor="lightgreen"))

ax.text(0.8, 0.45, outcomes,
        ha="center", va="top",
        bbox=dict(facecolor="wheat"))

ax.plot([0.5, 0.5, 0.2, 0.2],
        [0.60, 0.53, 0.53, 0.45], color="black")

ax.plot([0.5, 0.5, 0.8, 0.8],
        [0.60, 0.53, 0.53, 0.45], color="black")

ax.text(0.47, 0.58, "1")
ax.text(0.17, 0.48, "N")
ax.text(0.82, 0.48, "1")

ax.set_xlim(0, 1)
ax.set_ylim(0, 1)

plt.title("Student Database Schema")
plt.savefig("docs/database_schema.png", dpi=300)
plt.show()