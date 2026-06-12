import pandas as pd

# Load dataset
df = pd.read_excel("Dataset for Data Analytics (1).xlsx")

print("Dataset Loaded Successfully\n")

# Check missing values
print("Missing Values Before Cleaning:")
print(df.isnull().sum())

# Fill missing CouponCode values
df["CouponCode"] = df["CouponCode"].fillna("NO_COUPON")

# Check duplicate rows
duplicate_rows = df.duplicated().sum()

# Check duplicate Order IDs
duplicate_order_ids = df["OrderID"].duplicated().sum()

print("\nDuplicate Rows:", duplicate_rows)
print("Duplicate Order IDs:", duplicate_order_ids)

# Convert Date column to proper date format
df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

invalid_dates = df["Date"].isnull().sum()

print("Invalid Dates:", invalid_dates)

# Save cleaned file
df.to_excel("Cleaned_Dataset.xlsx", index=False)

print("\nCleaned file saved successfully!")