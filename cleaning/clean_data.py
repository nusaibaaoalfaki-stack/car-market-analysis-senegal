
import pandas as pd
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]
RAW_DIR = BASE_DIR / "data" / "raw"
CLEAN_DIR = BASE_DIR / "data" / "cleaned"

CLEAN_DIR.mkdir(parents=True, exist_ok=True)
def convert_to_number(series):
    cleaned = (
        series.astype("string")
        .str.replace(r"[^\d]", "", regex=True)
    )
    return pd.to_numeric(cleaned, errors="coerce")

def clean_dakar():
    file_path = RAW_DIR / "dakar.csv"
    df = pd.read_csv(file_path)

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower()

    # Remove duplicate rows
    df = df.drop_duplicates()
    df["price"] = convert_to_number(df["price"])
    df["mileage"] = convert_to_number(df["mileage"])
    print("Types after conversion:")
    print(df[["price", "mileage"]].dtypes)
    # Check missing values
    print("\nDakar - Missing values:")
    print(df.isnull().sum())

    # Save cleaned data
    df.to_csv(CLEAN_DIR / "dakar_cleaned.csv", index=False)
    print("Dakar data cleaned:", df.shape)


def clean_gaaraas():
    file_path = RAW_DIR / "gaaraas-com.csv"
    df = pd.read_csv(file_path)

    # Standardize column names
    df.columns = df.columns.str.strip().str.lower()

    # Remove duplicate rows
    df = df.drop_duplicates()
    df["price"] = convert_to_number(df["price"])
    df["mileage"] = convert_to_number(df["mileage"])
    print("Gaaraas types after conversion:")
    print(df[["price", "mileage"]].dtypes)
    # Check missing values
    print("\nGaaraas - Missing values:")
    print(df.isnull().sum())

    # Save cleaned data
    df.to_csv(CLEAN_DIR / "gaaraas_cleaned.csv", index=False)
    print("Gaaraas data cleaned:", df.shape)


if __name__ == "__main__":
    clean_dakar()
    clean_gaaraas()
