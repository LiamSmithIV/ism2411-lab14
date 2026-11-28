


import pandas as pd

df = pd.read_csv("data/messy_sales.csv")

# Exercise 1
print("=== Exercise 1: Inspect ===")
df.info()
print(df.isnull().sum())
print((df.isnull().mean() * 100).round(2))

# Data quality issues found:
# 1. Order Date is stored as text (str), not a date, so it can't be sorted or grouped by time yet.
# 2. Unit Price is text because of the "$" signs, so it can't be used in math until it's cleaned.
# 3. Customer ID has the most missing values: 362 rows (7.54%). Region is missing 111 (2.31%).

# Exercise 2
print("\n=== Exercise 2: Column names ===")
df.columns = df.columns.str.lower().str.replace(" ", "_")
print(df.columns.tolist())