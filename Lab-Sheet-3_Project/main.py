"""Student Academic Performance Analysis using Pandas and Matplotlib."""
import pandas as pd
import matplotlib.pyplot as plt

DATA_FILE = "students.csv"
df = pd.read_csv(DATA_FILE)
subjects = ["PythonMarks", "DBMSMarks", "AIMarks", "FinalExamMarks"]

# Clean data: convert numeric columns and fill missing values with column means.
for column in ["Attendance", "StudyHours", "AssignmentMarks", "InternalAssessmentMarks"] + subjects:
    df[column] = pd.to_numeric(df[column], errors="coerce")
    df[column] = df[column].fillna(df[column].mean())
df["AverageMarks"] = df[subjects].mean(axis=1)

print("STUDENT PERFORMANCE DATA")
print(df.to_string(index=False))
print("\nHigh-performing students (average >= 80):")
print(df[df["AverageMarks"] >= 80][["StudentName", "Department", "AverageMarks"]])
print("\nLow-performing students (average < 60):")
print(df[df["AverageMarks"] < 60][["StudentName", "Department", "AverageMarks"]])
print("\nSubject-wise average marks:")
print(df[subjects].mean().round(2))
print("\nDepartment-wise average marks:")
print(df.groupby("Department")["AverageMarks"].mean().round(2))
print("\nCorrelation of study hours and average marks:")
print(df[["StudyHours", "AverageMarks"]].corr().iloc[0, 1].round(3))
print("\nCorrelation of attendance and average marks:")
print(df[["Attendance", "AverageMarks"]].corr().iloc[0, 1].round(3))

# Visualizations required by the project brief.
df.groupby("Department")["AverageMarks"].mean().plot(kind="bar", title="Department-wise Average Performance", ylabel="Average Marks")
plt.tight_layout(); plt.savefig("department_performance.png"); plt.close()
df[subjects].mean().plot(kind="bar", title="Subject-wise Average Marks", ylabel="Average Marks")
plt.tight_layout(); plt.savefig("subject_performance.png"); plt.close()
plt.scatter(df["StudyHours"], df["AverageMarks"])
plt.title("Study Hours vs Average Marks"); plt.xlabel("Study Hours"); plt.ylabel("Average Marks")
plt.tight_layout(); plt.savefig("study_hours_vs_marks.png"); plt.close()
plt.scatter(df["Attendance"], df["AverageMarks"])
plt.title("Attendance vs Academic Performance"); plt.xlabel("Attendance (%)"); plt.ylabel("Average Marks")
plt.tight_layout(); plt.savefig("attendance_vs_marks.png"); plt.close()
print("\nCharts saved in the project folder.")
