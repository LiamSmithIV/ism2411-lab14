# ISM2411 Lab 14 — Clean a Messy Sales CSV
# Name: Liam Smith
#
# Reflection 1:
# Dropping the 65 dates that became NaT felt the most unclear. Some were junk like "TBD," but some
# could have been real orders in a different format. I would need to see the original orders to decide.
#
# Reflection 2:
# Yes, my comments in Exercises 3 and 6 explain why I filled, dropped, or kept data, not just what
# the code does. Someone new to the dataset could follow my reasoning from them.
#
# Reflection 3:
# I was surprised that one fake order showed $59,994 in revenue because of a 9,999 placeholder.
# I also didn't expect 83 orders with negative revenue, which were returns.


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

# Exercise 3
print("\n=== Exercise 3: Missing values ===")
print("Shape before:", df.shape)

# quantity_sold is the only numeric column with gaps, and only 1.96% of rows are missing.
# With that few gaps, filling with the mean keeps those orders without shifting the totals much.
df["quantity_sold"] = df["quantity_sold"].fillna(df["quantity_sold"].mean())

# Drop rows missing order_id or order_date. Without an ID we can't tell orders apart or find
# duplicates, and without a date the order can't be used in any time-based analysis.
# Together they're about 1% of rows, so dropping them loses very little.
df = df.dropna(subset=["order_id", "order_date"])

print("Shape after:", df.shape)
print(df.isnull().sum())

# Exercise 4
print("\n=== Exercise 4: Fix types ===")

df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce")
print("Dates that became NaT:", df["order_date"].isna().sum())

df = df.dropna(subset=["order_date"])

df["unit_price"] = (
    df["unit_price"]
    .str.replace("$", "", regex=False)
    .str.replace(",", "", regex=False)
    .str.strip()
    .astype(float)
)

df["quantity_sold"] = df["quantity_sold"].round().astype(int)

df["revenue"] = (df["unit_price"] * df["quantity_sold"]).round(2)

print(df.dtypes)

# Exercise 5
print("\n=== Exercise 5: Duplicates ===")
print("Duplicate rows:", df.duplicated().sum())
df = df.drop_duplicates()
print("Shape after removing duplicates:", df.shape)

# Exercise 6
print("\n=== Exercise 6: Describe ===")
print(df.describe())
print("Rows with quantity 9999:", (df["quantity_sold"] == 9999).sum())
print("Rows with negative revenue:", (df["revenue"] < 0).sum())

# Suspicious statistics from describe():
# 1. revenue max is $59,994, most likely a 9,999-quantity placeholder times a low price, not a
#    real sale. The revenue mean ($441) is about 3x the median ($145) because of extreme values.
# 2. unit_price and revenue go negative (min -$1,774.99 and -$3,268, 83 rows). These are
#    returns, where the business refunded the customer.

# Drop the 9,999 placeholder rows since they aren't real orders. If we were to keep them, it would
# overstate quantity and revenue. 
df = df[df["quantity_sold"] != 9999]

# Keep negative revenue. Returns are refunds. Removing them would overstate sales. 
print("Shape after dropping placeholders:", df.shape)

# Exercise 7
print("\n=== Exercise 7: Save ===")
df.to_csv("data/clean_sales.csv", index=False)

check = pd.read_csv("data/clean_sales.csv")
check.info()

check = pd.read_csv("data/clean_sales.csv", parse_dates=["order_date"])
print(check.dtypes)
print(check.shape)