
import pandas as pd

df = pd.read_csv("data/raw/sugar_kaggle.csv")

# Inspect one country and one year
sample = df[
    (df["Country"] == "Australia") &
    (df["Year"] == 1960)
]

print("Number of records:", len(sample))

columns = [
    "Country",
    "Year",
    "Country_Code",
    "Per_Capita_Sugar_Consumption",
    "GDP_Per_Capita",
    "Population",
    "Diabetes_Prevalence",
    "Obesity_Rate",
    "Processed_Food_Consumption",
    "Climate_Conditions"
]

print("\nSample records:")
print(sample[columns].to_string(index=False))

print("\nAll columns:")
print(df.columns.tolist())

print("\nUnique climate conditions:")
print(df["Climate_Conditions"].value_counts(dropna=False))
