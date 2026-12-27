import numpy as np
import pandas as pd

#1.---Numpy - employee performance scores---
scores = np.array([85,70,92,65,78,88,95,60,73,81])

print("Performance Scores:", scores)
print("First Score:", scores[0])
print("Last Score:", scores[-1])
print("Scores after adding 5 bonus:", scores + 5)
print("Mean:", np.mean(scores))
print("Median:", np.median(scores))
print("Standard Deviation:", np.std(scores))
print("Highest Score:", np.max(scores))
print("Lowest Score:", np.min(scores))

reshaped = scores.reshape(2,5)
print("\nReshaped Scores (2*5):\n", reshaped)

bonus_array = np.array([2,3,1,4,2,3,1,5,2,3])
print("Scores + Bonus Array:", scores + bonus_array)

# 2.---Pandas series - employee salary---
salary = pd.Series([60000,35000,75000,55000,40000],index=["Rahul","Anjali","Arjun","Meera","Kiran"])

print("\nEmployee Salaries:\n", salary)
print("\nRahul's Salary:", salary["Rahul"])
print("\nSalary after 10% increase:\n", salary * 1.10)
print("\nAverage Salary:", salary.mean())
print("Highest Salary:", salary.max())
print("\nEmployees earning above 50000:\n", salary[salary > 50000])

#3.---pandas dataframe - load csv---
df = pd.read_csv("employeetask.csv")

print("\nFirst 5 Records:\n", df.head())
print("\nColumn Names:", df.columns.tolist())
print("\nName and salary Columns:\n", df[["Name", "Salary"]])
print("\nEmployees with Salary > 50000:\n", df[df["Salary"] > 50000])
print("\nIT Department Employees:\n", df[df["Department"] == "IT"])

#4.---Clean and transform dataset---
df["Annual_Salary"] = df["Salary"] * 12
df["Bonus"] = df["Bonus"].fillna(0)

print("\nAfter Cleaning:\n", df)

df = df.drop(columns=["Emp_ID"])
print("\nAfter Removing Emp_ID Column:\n", df)

high_earners = df[df["Salary"] >= 60000]
print("\nHigh Earning Employees:\n", high_earners)

#5.---Merge with department dataset---
dept_data = pd.DataFrame({
    "Department": ["IT", "HR", "Finance"],
    "Manager": ["Vijay", "Priya", "Ramesh"],
    "Location": ["Kochi", "Trivandrum", "Calicut"]
})

final_report = pd.merge(df, dept_data, on="Department")
print("\nFinal Report:\n", final_report)