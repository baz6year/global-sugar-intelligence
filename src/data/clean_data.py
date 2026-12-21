
import pandas as pd
from pathlib import Path

# Paths
RAW_DIR = Path("data/raw")
PROCESSED_DIR = Path("data/processed")
PROCESSED_DIR.mkdir(parents=True, exist_ok=True)

# Load datasets
kaggle = pd.read_csv(RAW_DIR / "sugar_kaggle.csv")
who = pd.read_csv(RAW_DIR / "who_sugar_summarized.csv")

print("========== CLEANING KAGGLE DATA ==========")

# Remove exact duplicate rows
before = len(kaggle)
kaggle = kaggle.drop_duplicates()
print("Exact duplicates removed:", before - len(kaggle))

# Standardize data types
kaggle["Country"] = kaggle["Country"].astype("string").str.strip()
kaggle["Country_Code"] = (
    kaggle["Country_Code"].astype("string").str.strip().str.upper()
)
kaggle["Year"] = pd.to_numeric(kaggle["Year"], errors="coerce").astype("Int64")

# Convert numeric columns
for column in kaggle.columns:
    if column not in ["Country", "Country_Code", "Continent", "Region"]:
        kaggle[column] = pd.to_numeric(kaggle[column], errors="coerce")

# Keep missing values as missing.
# Do not replace NaN with 0 in binary columns.

# Save cleaned Kaggle data
kaggle.to_csv(
    PROCESSED_DIR / "kaggle_sugar_cleaned.csv",
    index=False
)

print("Kaggle rows:", len(kaggle))
print("Kaggle columns:", len(kaggle.columns))
print("Kaggle missing values:", kaggle.isnull().sum().sum())


print("\n========== CLEANING WHO DATA ==========")

# Select relevant WHO columns
who_clean = who[
    [
        "IndicatorCode",
        "Indicator",
        "SpatialDimValueCode",
        "Location",
        "Period",
        "FactValueNumeric"
    ]
].copy()

# Rename columns
who_clean = who_clean.rename(columns={
    "IndicatorCode": "indicator_code",
    "Indicator": "indicator",
    "SpatialDimValueCode": "country_code",
    "Location": "country",
    "Period": "year",
    "FactValueNumeric": "sugar_availability_g_day"
})

# Standardize data types
who_clean["country_code"] = (
    who_clean["country_code"].astype("string").str.strip().str.upper()
)
who_clean["country"] = who_clean["country"].astype("string").str.strip()
who_clean["year"] = pd.to_numeric(
    who_clean["year"], errors="coerce"
).astype("Int64")
who_clean["sugar_availability_g_day"] = pd.to_numeric(
    who_clean["sugar_availability_g_day"], errors="coerce"
)

# Remove exact duplicates
who_clean = who_clean.drop_duplicates()

# Save cleaned WHO data
who_clean.to_csv(
    PROCESSED_DIR / "who_sugar_cleaned.csv",
    index=False
)

print("WHO rows:", len(who_clean))
print("WHO columns:", len(who_clean.columns))
print("WHO missing values:", who_clean.isnull().sum().sum())

print("\n========== CLEANING COMPLETED ==========")
print("Files saved in:", PROCESSED_DIR)
