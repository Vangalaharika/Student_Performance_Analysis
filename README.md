
# Student Performance Analysis Dashboard

## Project Overview
The Student Performance Analysis Dashboard is an interactive web application developed using Python and Streamlit. It helps analyze students' academic performance, attendance, study hours, and results.

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Plotly
- Streamlit

## Features
- Total Students
- Average Marks
- Average Attendance
- Passed and Failed Students
- Department-wise Performance
- Subject-wise Performance
- Attendance vs Average Marks
- Study Hours vs Average Marks
- Interactive Department, Gender and Result Filters
- Student Records Table
- Download Student Report as CSV

## Project Structure
Student_Performance_Analysis/
- dataset/
  - student_data.csv
- generate_dataset.py
- data_analysis.py
- visualizations.py
- app.py
- requirements.txt
- .gitignore
- README.md

## Installation and Setup

1. Clone the repository.
2. Open the project folder in VS Code.
3. Create a virtual environment:

   py -m venv venv

4. Activate it on Windows:

   .\venv\Scripts\Activate.ps1

5. Install dependencies:

   py -m pip install -r requirements.txt

6. Run the dashboard:

   py -m streamlit run app.py

## Dataset
The project uses 500 sample student records generated using Python and NumPy.

## Author
Add your name here.
