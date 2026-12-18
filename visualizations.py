
import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("dataset/student_data.csv")

# 1. Department-wise average marks
department_marks = df.groupby("Department")["Average_Marks"].mean().reset_index()

fig1 = px.bar(
    department_marks,
    x="Department",
    y="Average_Marks",
    title="Department-wise Average Marks",
    color="Department"
)
fig1.show()

# 2. Subject-wise average marks
subject_marks = df[["Maths", "Science", "English"]].mean().reset_index()
subject_marks.columns = ["Subject", "Average_Marks"]

fig2 = px.bar(
    subject_marks,
    x="Subject",
    y="Average_Marks",
    title="Subject-wise Average Marks",
    color="Subject"
)
fig2.show()

# 3. Pass and fail analysis
result_count = df["Result"].value_counts().reset_index()
result_count.columns = ["Result", "Students"]

fig3 = px.pie(
    result_count,
    names="Result",
    values="Students",
    title="Pass and Fail Analysis"
)
fig3.show()

# 4. Attendance vs average marks
fig4 = px.scatter(
    df,
    x="Attendance",
    y="Average_Marks",
    color="Department",
    title="Attendance vs Student Performance"
)
fig4.show()

# 5. Study hours vs average marks
fig5 = px.scatter(
    df,
    x="Study_Hours",
    y="Average_Marks",
    color="Result",
    title="Study Hours vs Average Marks"
)
fig5.show()

print("All visualizations created successfully!")
