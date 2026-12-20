
import pandas as pd

df = pd.read_csv("data/raw/sugar_kaggle.csv")

# 1. Number of records per country-year
counts = (
    df.groupby(["Country", "Year"])
    .size()
    .reset_index(name="records_count")
)

print("\n========== RECORDS PER COUNTRY-YEAR ==========")

print(counts["records_count"].describe())

print("\nFirst 20 combinations:")
print(counts.head(20).to_string(index=False))

# 2. Check whether country-year rows have different values
print("\n========== VARIATION WITHIN COUNTRY-YEAR ==========")

columns = [
    "Per_Capita_Sugar_Consumption",
    "GDP_Per_Capita",
    "Population",
    "Diabetes_Prevalence"
]

variation = (
    df.groupby(["Country", "Year"])[columns]
    .nunique()
)

print("\nNumber of country-year groups with varying values:")
print((variation > 1).sum())

# 3. Check exact duplicates
print("\n========== EXACT DUPLICATES ==========")
print(df.duplicated().sum())

# 4. Check unique values
print("\n========== UNIQUE VALUES ==========")

for col in columns:
    print(f"\n{col}:")
    print("Unique:", df[col].nunique())
