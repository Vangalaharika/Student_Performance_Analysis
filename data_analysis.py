
import pandas as pd

# Load student dataset
df = pd.read_csv("dataset/student_data.csv")

# Display first five records
print("STUDENT DATA")
print(df.head())

# Total number of students
total_students = len(df)

# Average marks
average_marks = df["Average_Marks"].mean()

# Average attendance
average_attendance = df["Attendance"].mean()

# Total passed students
passed_students = (df["Result"] == "Pass").sum()

# Total failed students
failed_students = (df["Result"] == "Fail").sum()

# Highest average marks
highest_marks = df["Average_Marks"].max()

# Lowest average marks
lowest_marks = df["Average_Marks"].min()

print("\nSTUDENT PERFORMANCE SUMMARY")
print("--------------------------------")
print("Total Students:", total_students)
print("Average Marks:", round(average_marks, 2))
print("Average Attendance:", round(average_attendance, 2))
print("Passed Students:", passed_students)
print("Failed Students:", failed_students)
print("Highest Marks:", highest_marks)
print("Lowest Marks:", lowest_marks)

# Department-wise performance
print("\nDEPARTMENT-WISE PERFORMANCE")
department_analysis = df.groupby("Department")["Average_Marks"].mean()
print(department_analysis.round(2))

# Subject-wise average marks
print("\nSUBJECT-WISE PERFORMANCE")
print(df[["Maths", "Science", "English"]].mean().round(2))
