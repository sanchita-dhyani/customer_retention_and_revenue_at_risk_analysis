# ==========================================
# STEP 3: DATA CLEANING
# ==========================================

# 1. Import Libraries
import numpy as np
import pandas as pd

# 2. Load Raw Dataset
df = pd.read_csv(r"C:\Users\Pradeep Kumar\OneDrive\Desktop\cell2cell_customer_retention_analytics\dataset\cell2cell_raw_dataset.csv")

# 3. Clean Column Names
df.columns = df.columns.str.strip()

# 4. Clean Text Values
categorical_columns = df.select_dtypes(include="object").columns

for column in categorical_columns:
    df[column] = df[column].str.strip()

# 5. Handle Blank and Unknown Values
df.replace(r"^\s*$", np.nan, regex=True, inplace=True)

df.replace({
    "unknown": "Unknown",
    "UNKNOWN": "Unknown"
}, inplace=True)

# 6. Handle Infinite Values
numeric_columns = df.select_dtypes(include=np.number).columns

df[numeric_columns] = df[numeric_columns].replace(
    [np.inf, -np.inf], np.nan)

# 7. Remove Exact Duplicate Records
duplicate_count = df.duplicated().sum()
df.drop_duplicates(inplace=True)

print("Duplicate Rows Removed:", duplicate_count)

# 8. Clean Churn Column
df["Churn"] = df["Churn"].astype("string").str.strip().str.lower()

df["Churn"] = df["Churn"].replace({
    "yes": "Yes",
    "no": "No"})

invalid_churn = ~df["Churn"].isin(["Yes", "No"])
invalid_count = invalid_churn.sum()

df = df.loc[~invalid_churn].copy()

print("Invalid Churn Records Removed:", invalid_count)

# 9. Standardize Yes/No Categorical Columns
yes_no_columns = [
    "ChildrenInHH", "HandsetRefurbished", "HandsetWebCapable",
    "TruckOwner", "RVOwner", "BuysViaMailOrder",
    "RespondsToMailOffers", "OptOutMailings", "NonUSTravel",
    "OwnsComputer", "HasCreditCard", "NewCellphoneUser",
    "NotNewCellphoneUser", "MadeCallToRetentionTeam"]

for column in yes_no_columns:
    if column in df.columns:
        df[column] = df[column].astype("string").str.strip().str.lower()
        df[column] = df[column].replace({
            "yes": "Yes",
            "no": "No"})

# 10. Convert HandsetPrice into Numeric Format
df["HandsetPrice"] = pd.to_numeric(
    df["HandsetPrice"], errors="coerce")

# 11. Handle Invalid CurrentEquipmentDays
invalid_equipment_days = (df["CurrentEquipmentDays"] < 0).sum()

df.loc[
    df["CurrentEquipmentDays"] < 0,
    "CurrentEquipmentDays"] = np.nan

print("Invalid Equipment Days Replaced:", invalid_equipment_days)

# 12. Handle Zero Age Values
for column in ["AgeHH1", "AgeHH2"]:
    df.loc[df[column] == 0, column] = np.nan

# 13. Handle Missing Categorical Values
categorical_columns = df.select_dtypes(
    include=["object", "string"]).columns

for column in categorical_columns:
    df[column] = df[column].fillna("Unknown")

# 14. Handle Missing Numeric Values
numeric_columns = df.select_dtypes(include=np.number).columns

numeric_columns = numeric_columns.drop(
    "CustomerID", errors="ignore")

for column in numeric_columns:
    if df[column].isnull().sum() > 0:
        # Create Missing Value Indicator
        df[column + "_WasMissing"] = df[column].isnull().astype(int)

        # Replace Missing Values with Median
        median_value = df[column].median()
        if pd.notna(median_value):
            df[column] = df[column].fillna(median_value)

# 15. Final Data Type Validation
print("\nDATA TYPES AFTER CLEANING")
print(df.dtypes)

# 16. Final Missing Value Validation
print("\nMISSING VALUES AFTER CLEANING")

missing_report = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),
    "Missing_Percentage": (df.isnull().sum() / len(df)) * 100})

print(missing_report[missing_report["Missing_Count"] > 0]
    .sort_values(by="Missing_Percentage", ascending=False))

# 17. Final Dataset Validation
print("\nFINAL DATASET VALIDATION")

print("Total Rows:", df.shape[0])
print("Total Columns:", df.shape[1])
print("Duplicate Rows:", df.duplicated().sum())
print("Total Missing Values:", df.isnull().sum().sum())

print("Total Infinite Values:", np.isinf(
    df.select_dtypes(include=np.number)
).sum().sum())

print("\nCHURN DISTRIBUTION")
print(df["Churn"].value_counts())

print("\nCHURN PERCENTAGE")
print(df["Churn"].value_counts(normalize=True) * 100)

# 18. Save Cleaned Dataset
df.to_csv(r"C:\Users\Pradeep Kumar\OneDrive\Desktop\cell2cell_customer_retention_analytics\dataset\cell2cell_cleaned_dataset.csv",index=False)

print("\nCleaned Dataset Saved Successfully")

print("\n========== DATA CLEANING COMPLETED ==========")