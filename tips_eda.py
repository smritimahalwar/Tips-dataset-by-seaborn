import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# 1. Load Dataset

tips = sns.load_dataset("tips")
# Save as CSV
tips.to_csv("tips.csv", index=False)

# 2. Basic Exploration

print("Shape of dataset:", tips.shape)
print("\nColumn info:")
print(tips.info())
print("\nSummary statistics:")
print(tips.describe())
print("\nMissing values:")
print(tips.isnull().sum())

# 3. Univariate Analysis

sns.histplot(tips['tip'], kde=True)
plt.title("Distribution of Tips")
plt.show()

sns.histplot(tips['total_bill'], kde=True)
plt.title("Distribution of Total Bill")
plt.show()

sns.countplot(x='day', data=tips)
plt.title("Count of Records by Day")
plt.show()

# 4. Bivariate Analysis

sns.scatterplot(x='total_bill', y='tip', data=tips)
plt.title("Total Bill vs Tip")
plt.show()

sns.boxplot(x='sex', y='tip', data=tips)
plt.title("Tips by Gender")
plt.show()

sns.boxplot(x='day', y='tip', data=tips)
plt.title("Tips by Day")
plt.show()

# 5. Multivariate Analysis

sns.scatterplot(x='total_bill', y='tip', hue='sex', data=tips)
plt.title("Bill vs Tip by Gender")
plt.show()

sns.scatterplot(x='total_bill', y='tip', hue='smoker', data=tips)
plt.title("Bill vs Tip by Smoker Status")
plt.show()

print("\nEDA Completed Successfully!")

# 6. Problem Statement Analysis
# What factors influence tip size?

# Derived feature: Tip percentage
tips['tip_pct'] = tips['tip'] / tips['total_bill'] * 100

# Bill vs Tip Percentage
sns.scatterplot(x='total_bill', y='tip_pct', data=tips)
plt.title("Bill vs Tip Percentage")
plt.show()

# Demographics
sns.boxplot(x='sex', y='tip_pct', data=tips)
plt.title("Tip % by Gender")
plt.show()

sns.boxplot(x='smoker', y='tip_pct', data=tips)
plt.title("Tip % by Smoker Status")
plt.show()

# Dining Context
sns.boxplot(x='day', y='tip_pct', data=tips)
plt.title("Tip % by Day")
plt.show()

sns.boxplot(x='time', y='tip_pct', data=tips)
plt.title("Tip % by Meal Time")
plt.show()

# Group Size
sns.boxplot(x='size', y='tip_pct', data=tips)
plt.title("Tip % by Group Size")
plt.show()

# Correlation Heatmap (numeric columns only)
numeric_cols = tips.select_dtypes(include=['float64', 'int64'])
sns.heatmap(numeric_cols.corr(), annot=True, cmap="coolwarm")
plt.title("Correlation Heatmap (Numeric Features)")
plt.show()

print("\nProblem Statement Analysis Completed Successfully!")