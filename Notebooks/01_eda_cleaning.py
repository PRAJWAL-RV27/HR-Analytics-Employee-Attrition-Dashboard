"""
HR Analytics & Employee Attrition Analysis
Step 1: Data Cleaning & Exploratory Data Analysis (EDA)
Dataset: IBM HR Analytics Employee Attrition (1,470 records, 35 columns)
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# -----------------------------
# 1. Load the dataset
# -----------------------------
df = pd.read_csv("../data/WA_Fn-UseC_-HR-Employee-Attrition.csv")

print("Shape of dataset:", df.shape)
print("\nFirst 5 rows:")
print(df.head())

print("\nColumn data types:")
print(df.dtypes)

# -----------------------------
# 2. Check for missing values & duplicates
# -----------------------------
print("\nMissing values per column:")
print(df.isnull().sum().sum(), "total missing values")

print("\nDuplicate rows:", df.duplicated().sum())

# -----------------------------
# 3. Drop columns that add no analytical value
# -----------------------------
cols_to_drop = ["EmployeeCount", "StandardHours", "Over18"]
df = df.drop(columns=cols_to_drop)
print(f"\nDropped constant columns: {cols_to_drop}")
print("New shape:", df.shape)

# -----------------------------
# 4. Map numeric satisfaction codes to readable labels
# -----------------------------
satisfaction_map = {1: "Low", 2: "Medium", 3: "High", 4: "Very High"}
worklife_map = {1: "Bad", 2: "Good", 3: "Better", 4: "Best"}

df["JobSatisfactionLabel"] = df["JobSatisfaction"].map(satisfaction_map)
df["EnvironmentSatisfactionLabel"] = df["EnvironmentSatisfaction"].map(satisfaction_map)
df["WorkLifeBalanceLabel"] = df["WorkLifeBalance"].map(worklife_map)

# -----------------------------
# 5. Quick attrition overview
# -----------------------------
attrition_rate = (df["Attrition"] == "Yes").mean() * 100
print(f"\nOverall Attrition Rate: {attrition_rate:.1f}%")

print("\nAttrition by Department:")
print(df.groupby("Department")["Attrition"].apply(lambda x: (x == "Yes").mean() * 100).round(1))

print("\nAverage tenure (YearsAtCompany) by Attrition status:")
print(df.groupby("Attrition")["YearsAtCompany"].mean().round(1))

print("\nAverage Job Satisfaction by Attrition status:")
print(df.groupby("Attrition")["JobSatisfaction"].mean().round(2))

# -----------------------------
# 6. Save cleaned dataset for MySQL import
# -----------------------------
df.to_csv("../data/HR_Attrition_Cleaned.csv", index=False)
print("\nCleaned dataset saved to data/HR_Attrition_Cleaned.csv")

# -----------------------------
# 7. Quick visualizations
# -----------------------------
plt.figure(figsize=(6, 4))
sns.countplot(data=df, x="Attrition", hue="Attrition", legend=False)
plt.title("Employee Attrition Count")
plt.savefig("../screenshots/attrition_count.png", dpi=150, bbox_inches="tight")
plt.close()

plt.figure(figsize=(8, 5))
sns.barplot(data=df, x="Department", y="MonthlyIncome", hue="Attrition", estimator=np.mean)
plt.title("Average Monthly Income by Department & Attrition")
plt.savefig("../screenshots/income_by_dept_attrition.png", dpi=150, bbox_inches="tight")
plt.close()

plt.figure(figsize=(7, 5))
sns.boxplot(data=df, x="Attrition", y="YearsAtCompany")
plt.title("Tenure Distribution by Attrition")
plt.savefig("../screenshots/tenure_by_attrition.png", dpi=150, bbox_inches="tight")
plt.close()

print("\nCharts saved to screenshots/ folder.")
print("\nDone! Open HR_Attrition_Cleaned.csv next for the MySQL step.")