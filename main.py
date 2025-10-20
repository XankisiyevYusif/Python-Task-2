import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats

students = pd.read_excel('students_performance.xlsx')

# Task1
# print(students.head(5))
# print(students.tail(5))
# print(students.sample(3))

# Task 2
# print(students.info())

# Task 3
# print(students.describe())
# print(students["GPA"].median())
# print(students["GPA"].mean())
# print(students["GPA"].std())

# Task 4
# print(students["HasScholarship"].dtype)
# print(students["AttendanceRate"].dtype)
# students["HasScholarship"]=students["HasScholarship"].map({"0":False,"1":True}).astype(bool)
# print(students["HasScholarship"].dtype)

# Task 5
# students.fillna({students["Department"]:students["GPA"].median()}, inplace=True)
# students.fillna({students["Department"]:students["Department"].mode()[0]}, inplace=True)
# print(students.isnull().sum())

# Task 6
# print(students["Department"].value_counts())

#Task 7
# print(students["MathScore"].median())
# print(students["MathScore"].mean())

# Task 8
# print(students.groupby("HasScholarship")["GPA"].mean())

# Task 9
# corr_matrix = students[["GPA", "MathScore", "ReadingScore", "WritingScore", "AttendanceRate"]].corr()
# print(corr_matrix)

# Task 10
# Q1 = students["MathScore"].quantile(0.25)
# Q3 = students["MathScore"].quantile(0.75)
# IQR = Q3 - Q1
#
# lower_bound = Q1 - 1.5 * IQR
# upper_bound = Q3 + 1.5 * IQR
#
# outliers_iqr = students[(students["MathScore"] < lower_bound) | (students["MathScore"] > upper_bound)]
# print(lower_bound, upper_bound, outliers_iqr)

# Task 11
# students["zscore_math"] = stats.zscore(students["MathScore"])
# students["zscore_gpa"] = stats.zscore(students["GPA"])
# outliers_z = students[(students["zscore_math"].abs() > 3) | (students["zscore_gpa"].abs() > 3)]
# print(outliers_z[["StudentID", "MathScore", "GPA", "zscore_math", "zscore_gpa"]])

# Task 12
# print(students.groupby("Department")["GPA"].agg(["mean","median","count"]))

# Taks 13
# print(students.groupby("Gender")[["GPA", "MathScore"]].median())

# Task 14
# plt.figure(figsize=(10,4))
# plt.subplot(1,2,1)
# sns.histplot(students["GPA"], kde=True, bins=15)
# plt.title("GPA Paylanmasi")
#
# plt.subplot(1,2,2)
# sns.histplot(students["MathScore"], kde=True, bins=15)
# plt.title("MathScore Paylanmasi")
# plt.show()
#
# plt.figure(figsize=(10,5))
# sns.boxplot(x="Department", y="GPA", data=students)
# plt.title("Fakültələr üzrə GPA Paylanmasi")
# plt.xticks(rotation=45)
# plt.show()
#
# plt.figure(figsize=(8,6))
# sns.scatterplot(x="AttendanceRate", y="GPA", hue="HasScholarship", data=students)
# plt.title("AttendanceRate vs GPA (color = HasScholarship)")
# plt.show()