
import pandas as pd

df = pd.read_csv("data/raw/sugar_kaggle.csv")

print("========== DATA QUALITY CHECK ==========")

# Number of unique values per column
print("\nUnique values:")
print(df.nunique().sort_values().to_string())

# Population range
print("\nPopulation range:")
print(df["Population"].describe())

# Check whether population changes across years
print("\nAustralia population by year:")
print(
    df[df["Country"] == "Australia"]
    .groupby("Year")["Population"]
    .agg(["min", "mean", "max"])
    .head(10)
)

# Check encoded climate categories
print("\nClimate conditions:")
print(df["Climate_Conditions"].value_counts().sort_index())

# Missing values
print("\nMissing values:")
print(df.isnull().sum()[df.isnull().sum() > 0])

print("\nGov_Tax values:")
print(df["Gov_Tax"].value_counts(dropna=False))

print("\nEducation_Campaign values:")
print(df["Education_Campaign"].value_counts(dropna=False))

print("\nGov_Subsidies values:")
print(df["Gov_Subsidies"].value_counts(dropna=False))