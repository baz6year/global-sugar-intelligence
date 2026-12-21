
import pandas as pd

# Load datasets
kaggle = pd.read_csv("data/raw/sugar_kaggle.csv")
who = pd.read_csv("data/raw/who_sugar_summarized.csv")

# =====================================
# 1. KAGGLE ANALYSIS
# =====================================

print("\n========== KAGGLE ANALYSIS ==========")

print("\nCountries:")
print(kaggle["Country"].nunique())
print(kaggle["Country"].unique())

print("\nYears:")
print(kaggle["Year"].min(), "-", kaggle["Year"].max())

print("\nSugar consumption statistics:")
print(kaggle["Per_Capita_Sugar_Consumption"].describe())

print("\nGDP statistics:")
print(kaggle["GDP_Per_Capita"].describe())

print("\nUnique country-year combinations:")
print(
    kaggle[["Country_Code", "Year"]]
    .drop_duplicates()
    .shape[0]
)

# =====================================
# 2. WHO ANALYSIS
# =====================================

print("\n========== WHO ANALYSIS ==========")

print("\nIndicator:")
print(who["Indicator"].unique())

print("\nNumber of countries:")
print(who["Location"].nunique())

print("\nCountries:")
print(who["Location"].unique())

print("\nYears:")
print(who["Period"].min(), "-", who["Period"].max())

print("\nWHO values:")
print(who["FactValueNumeric"].describe())

print("\nWHO sample:")
print(
    who[
        [
            "Location",
            "SpatialDimValueCode",
            "Period",
            "FactValueNumeric",
            "Value"
        ]
    ].head(10).to_string(index=False)
)

# =====================================
# 3. COUNTRY OVERLAP
# =====================================

print("\n========== COUNTRY OVERLAP ==========")

kaggle_countries = set(kaggle["Country_Code"].dropna().unique())
who_countries = set(who["SpatialDimValueCode"].dropna().unique())

common = kaggle_countries.intersection(who_countries)

print("Kaggle countries:", len(kaggle_countries))
print("WHO countries:", len(who_countries))
print("Common countries:", len(common))

print("\nCommon country codes:")
print(sorted(common))

# =====================================
# 4. YEAR OVERLAP
# =====================================

print("\n========== YEAR OVERLAP ==========")

kaggle_years = set(kaggle["Year"].unique())
who_years = set(who["Period"].unique())

common_years = kaggle_years.intersection(who_years)

print("Kaggle years:", len(kaggle_years))
print("WHO years:", len(who_years))
print("Common years:", sorted(common_years))

print("\nTotal common country-year combinations:")

kaggle_keys = set(
    zip(kaggle["Country_Code"], kaggle["Year"])
)

who_keys = set(
    zip(who["SpatialDimValueCode"], who["Period"])
)

print(len(kaggle_keys.intersection(who_keys)))
