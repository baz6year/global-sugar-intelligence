
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data/raw")

files = [
    DATA_DIR / "sugar_kaggle.csv",
    DATA_DIR / "who_sugar_summarized.csv"
]

for file in files:
    print("\n" + "=" * 60)
    print(f"FILE: {file.name}")
    print("=" * 60)

    if not file.exists():
        print("File not found!")
        continue

    df = pd.read_csv(file)

    print("\nShape:")
    print(df.shape)

    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nFirst 5 rows:")
    print(df.head())

    print("\nDuplicates:")
    print(df.duplicated().sum())
