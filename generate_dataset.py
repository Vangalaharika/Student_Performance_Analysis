
import pandas as pd
import numpy as np
import os

# Generate 500 student records
np.random.seed(42)

students = 500

data = {
    "Student_ID": range(1, students + 1),
    "Name": [f"Student_{i}" for i in range(1, students + 1)],
    "Gender": np.random.choice(["Male", "Female"], students),
    "Age": np.random.randint(17, 23, students),
    "Department": np.random.choice(
        ["CSE", "ECE", "EEE", "Mechanical", "Civil"], students
    ),
    "Maths": np.random.randint(35, 101, students),
    "Science": np.random.randint(35, 101, students),
    "English": np.random.randint(35, 101, students),
    "Attendance": np.random.randint(50, 101, students),
    "Study_Hours": np.random.randint(1, 9, students)
}

df = pd.DataFrame(data)

# Calculate average marks
df["Average_Marks"] = df[
    ["Maths", "Science", "English"]
].mean(axis=1).round(2)

# Assign result
df["Result"] = np.where(df["Average_Marks"] >= 40, "Pass", "Fail")

# Create dataset folder if it doesn't exist
os.makedirs("dataset", exist_ok=True)

# Save CSV file
df.to_csv("dataset/student_data.csv", index=False)

print("Student dataset generated successfully!")
print(df.head())
print("\nTotal Students:", len(df))
