import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# Load student dataset
df = pd.read_csv("Student.csv")
# Display student information
print("STUDENT ACADEMIC PERFORMANCE ANALYSIS")
print("-------------------------------------")
print("\nStudent Dataset:")
print(df)
#Missing Values
print("\n Checking Missing Values")
print(df.isnull().sum())
# Calculate Average Marks
df["Average"] = df[["Python", "Maths", "English"]].mean(axis=1)
print("\nStudent Average Marks:")
print(df[["Name", "Average"]])
# Grade Calculation
def calculate_grade(avg):

    if avg >= 90:
        return "Excellent"

    elif avg >= 80:
        return "Very Good"

    elif avg >= 70:
        return "Good"

    elif avg >= 60:
        return "Need Improvement"

    else:
        return "Fail"
df["Grade"] = df["Average"].apply(calculate_grade)
print("\nSTUDENT PERFORMANCE ")
print(df[[ "Name", "Grade"]])
# Student Performance
High=df[df["Average"]>=80]
print("\nHigh Performance Student")
print(High[["Name","Average"]])
Low=df[df["Average"]<60]
print("\nLow Performance Student")
print(Low[["Name","Average"]])
# Project Findings

print("\nPROJECT FINDINGS")

# Class Average
class_average = df["Average"].mean()
print("Class Average:", round(class_average, 2))

# Top Performing Student
top_student = df.loc[df["Average"].idxmax()]

print("Top Performing Student:", top_student["Name"])
print("Highest Average:", round(top_student["Average"], 2))

# Subject-wise Average
print("\nSubject-wise Average:")

print(df[["Python", "Maths", "English"]].mean())
#Bar Chart
plt.figure(figsize=(8, 5))
plt.bar(df["Name"],df["Average"])
plt.xlabel("Student Performance")
plt.ylabel("Average Marks")
plt.title("Student performance")
plt.show()
#Pie Chart
plt.figure(figsize=(6, 6))
Subjects=["Python","Maths","English"]
Values = [
    df["Python"].mean(),
    df["Maths"].mean(),
    df["English"].mean()
]
plt.pie(Values, labels=Subjects, autopct="%1.1f%%")
plt.title("Subject-wise Performance")
plt.show()

