
import streamlit as st
import pandas as pd
import plotly.express as px

# Page configuration
st.set_page_config(
    page_title="Student Performance Dashboard",
    page_icon="🎓",
    layout="wide"
)

# Load dataset
df = pd.read_csv("dataset/student_data.csv")

# Dashboard title
st.title("🎓 Student Performance Analysis Dashboard")
st.write("Analyze student marks, attendance and academic performance.")

# Sidebar filters
st.sidebar.header("Filter Students")

department = st.sidebar.multiselect(
    "Select Department",
    options=sorted(df["Department"].unique()),
    default=sorted(df["Department"].unique())
)

gender = st.sidebar.multiselect(
    "Select Gender",
    options=sorted(df["Gender"].unique()),
    default=sorted(df["Gender"].unique())
)

result = st.sidebar.multiselect(
    "Select Result",
    options=sorted(df["Result"].unique()),
    default=sorted(df["Result"].unique())
)

# Filter dataset
filtered_df = df[
    (df["Department"].isin(department)) &
    (df["Gender"].isin(gender)) &
    (df["Result"].isin(result))
].copy()

# KPI calculations
total_students = len(filtered_df)

average_marks = (
    filtered_df["Average_Marks"].mean()
    if total_students > 0 else 0
)

average_attendance = (
    filtered_df["Attendance"].mean()
    if total_students > 0 else 0
)

passed_students = (filtered_df["Result"] == "Pass").sum()
failed_students = (filtered_df["Result"] == "Fail").sum()

# KPI cards
st.subheader("Student Performance Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Students", total_students)
col2.metric("Average Marks", round(average_marks, 2))
col3.metric("Average Attendance", f"{average_attendance:.2f}%")
col4.metric("Passed Students", passed_students)

st.divider()

if total_students > 0:

    # Department-wise performance
    st.subheader("Department-wise Average Marks")

    dept_data = filtered_df.groupby(
        "Department"
    )["Average_Marks"].mean().reset_index()

    fig1 = px.bar(
        dept_data,
        x="Department",
        y="Average_Marks",
        color="Department",
        title="Average Marks by Department"
    )
    st.plotly_chart(fig1, use_container_width=True)

    # Subject-wise performance
    st.subheader("Subject-wise Performance")

    subject_data = filtered_df[
        ["Maths", "Science", "English"]
    ].mean().reset_index()

    subject_data.columns = ["Subject", "Average Marks"]

    fig2 = px.bar(
        subject_data,
        x="Subject",
        y="Average Marks",
        color="Subject",
        title="Average Marks by Subject"
    )
    st.plotly_chart(fig2, use_container_width=True)

    # Pass and fail analysis
    st.subheader("Pass and Fail Analysis")

    result_data = filtered_df["Result"].value_counts().reset_index()
    result_data.columns = ["Result", "Students"]

    fig3 = px.pie(
        result_data,
        names="Result",
        values="Students",
        title="Student Results"
    )
    st.plotly_chart(fig3, use_container_width=True)

    # Attendance analysis
    st.subheader("Attendance vs Average Marks")

    fig4 = px.scatter(
        filtered_df,
        x="Attendance",
        y="Average_Marks",
        color="Department",
        title="Attendance and Academic Performance"
    )
    st.plotly_chart(fig4, use_container_width=True)

    # Study hours analysis
    st.subheader("Study Hours vs Average Marks")

    fig5 = px.scatter(
        filtered_df,
        x="Study_Hours",
        y="Average_Marks",
        color="Result",
        title="Study Hours and Academic Performance"
    )
    st.plotly_chart(fig5, use_container_width=True)

    # Student data table
    st.subheader("Student Records")

    st.dataframe(filtered_df, use_container_width=True)

    # Download report
    csv = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="Download Student Report",
        data=csv,
        file_name="student_performance_report.csv",
        mime="text/csv"
    )

else:
    st.warning("No students found for the selected filters.")

st.success("Student Performance Dashboard Loaded Successfully!")
