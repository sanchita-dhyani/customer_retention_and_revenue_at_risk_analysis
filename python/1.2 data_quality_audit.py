# ==========================================
# STEP 2: DATA QUALITY AUDIT
# ==========================================

# 1. Import Libraries
import numpy as np
import pandas as pd

# 2. Load Dataset
df = pd.read_csv(r"C:\Users\Pradeep Kumar\OneDrive\Desktop\cell2cell_customer_retention_analytics\dataset\cell2cell_raw_dataset.csv")

# 3. Missing Values Audit
missing_values = df.isnull().sum()

missing_report = pd.DataFrame({
    "Missing_Count": missing_values,
    "Missing_Percentage": (missing_values / len(df)) * 100})

print("MISSING VALUES AUDIT")
print(missing_report[missing_report["Missing_Count"] > 0]
      .sort_values(by="Missing_Percentage", ascending=False))

# 4. Duplicate Records Audit
print("\nDUPLICATE RECORDS AUDIT")
print("Exact Duplicate Rows:", df.duplicated().sum())

# 5. Numeric Values Audit
print("\nNUMERIC VALUES AUDIT")
numeric_columns = df.select_dtypes(include=np.number).columns

for column in numeric_columns:
    print("\nColumn:", column)
    print("Negative Values:", (df[column] < 0).sum())
    print("Zero Values:", (df[column] == 0).sum())

# 6. Categorical Consistency Audit
print("\nCATEGORICAL CONSISTENCY AUDIT")
categorical_columns = df.select_dtypes(include="object").columns

for column in categorical_columns:
    print("\nColumn:", column)
    print(df[column].value_counts(dropna=False).head(20))

# 7. Churn Column Validation
print("Churn Distribution:")
print(df["Churn"].value_counts(dropna=False))

valid_churn_values = ["Yes", "No"]
invalid_churn = ~df["Churn"].isin(valid_churn_values)

print("Invalid Churn Values:", invalid_churn.sum())

# 8. Outlier Detection Using IQR
print("\nOUTLIER DETECTION")

for column in numeric_columns:
    Q1 = df[column].quantile(0.25)
    Q3 = df[column].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[column] < lower_limit) |
        (df[column] > upper_limit)
    ]

    print("\nColumn:", column)
    print("Outlier Count:", len(outliers))

# 9. Infinite Values Audit
numeric_data = df.select_dtypes(include=np.number)
infinite_values = np.isinf(numeric_data).sum().sum()
print("Total Infinite Values:", infinite_values)

# 10. Final Data Quality Summary
print("\nFINAL DATA QUALITY SUMMARY")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print("Total Missing Values:", df.isnull().sum().sum())
print("Total Duplicate Rows:", df.duplicated().sum())
print("Total Infinite Values:", infinite_values)

print("\n========== DATA QUALITY AUDIT COMPLETED ==========")