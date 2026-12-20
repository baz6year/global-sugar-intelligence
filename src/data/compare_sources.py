
import pandas as pd
from pathlib import Path

OUTPUT_DIR = Path("data/processed")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

kaggle = pd.read_csv(
    "data/raw/sugar_kaggle.csv"
)

who = pd.read_csv(
    "data/raw/who_sugar_summarized.csv"
)

# Filter Kaggle data for 2019
kaggle_2019 = kaggle[kaggle["Year"] == 2019]

# Aggregate repeated country-year observations
kaggle_2019 = (
    kaggle_2019.groupby(
        ["Country_Code", "Country"],
        as_index=False
    )
    ["Per_Capita_Sugar_Consumption"]
    .mean()
)

# Select relevant WHO columns
who_clean = who[
    [
        "SpatialDimValueCode",
        "Location",
        "Period",
        "FactValueNumeric"
    ]
].copy()

who_clean = who_clean.rename(columns={
    "SpatialDimValueCode": "Country_Code",
    "Location": "WHO_Country",
    "FactValueNumeric": "WHO_Sugar_Availability"
})

# Merge using ISO country codes
comparison = pd.merge(
    kaggle_2019,
    who_clean,
    on="Country_Code",
    how="inner"
)

print("\n========== SOURCE COMPARISON ==========")
print("Matched countries:", len(comparison))

print(
    comparison[
        [
            "Country",
            "Per_Capita_Sugar_Consumption",
            "WHO_Sugar_Availability"
        ]
    ].to_string(index=False)
)
comparison.to_csv(
    OUTPUT_DIR / "sugar_source_comparison_2019.csv",
    index=False
)

print("\nComparison saved successfully!")

print("\nComparison saved successfully!")
