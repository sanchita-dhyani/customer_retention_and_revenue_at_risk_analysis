# ==========================================
# STEP 1: DATA PROFILING
# ==========================================

# 1. Import Library
import pandas as pd

# 2. Load Dataset
df = pd.read_csv(r"C:\Users\Pradeep Kumar\OneDrive\Desktop\cell2cell_customer_retention_analytics\dataset\cell2cell_raw_dataset.csv")

# 3. Dataset Dimensions
print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])

# 4. Display First and Last Records
print("FIRST 5 RECORDS")
print(df.head())
print("LAST 5 RECORDS")
print(df.tail())

# 5. Dataset Information
df.info()

# 6. Statistical Summary
print(df.describe().T)

# 7. Categorical Column Summary
print(df.describe(include="object").T)

# 8. Missing Values
missing_values = df.isnull().sum()

missing_report = pd.DataFrame({
    "Missing_Count": missing_values,
    "Missing_Percentage": (missing_values / len(df)) * 100})

print(missing_report[missing_report["Missing_Count"] > 0]
      .sort_values(by="Missing_Percentage", ascending=False))

# 9. Duplicate Records
print("Total Duplicate Rows:", df.duplicated().sum())

# 10. Unique Values
for column in df.columns:
    print(f"{column}: {df[column].nunique()} unique values")

# 11. Data Types Distribution
print(df.dtypes.value_counts())

# 12. Churn Distribution
print(df["Churn"].value_counts())
print("\nChurn Percentage:")
print(df["Churn"].value_counts(normalize=True) * 100)

print("\n========== DATA PROFILING COMPLETED ==========")