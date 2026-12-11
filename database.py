
import sqlite3
import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DB_DIR = BASE_DIR / "database"
CLEAN_DIR = BASE_DIR / "data" / "cleaned"
RAW_DIR = BASE_DIR / "data" / "raw"

DB_DIR.mkdir(parents=True, exist_ok=True)

DB_PATH = DB_DIR / "cars.db"


def import_csv_to_database():
    conn = sqlite3.connect(DB_PATH)

    try:
        # Import cleaned Dakar data
        dakar = pd.read_csv(CLEAN_DIR / "dakar_cleaned.csv")
        dakar.to_sql(
            "dakar_cars",
            conn,
            if_exists="replace",
            index=False
        )

        # Import cleaned Gaaraas data
        gaaraas = pd.read_csv(CLEAN_DIR / "gaaraas_cleaned.csv")
        gaaraas.to_sql(
            "gaaraas_cars",
            conn,
            if_exists="replace",
            index=False
        )

        # Import new Selenium data
        selenium_file = RAW_DIR / "dakar_selenium_data.csv"

        if selenium_file.exists():
            selenium_data = pd.read_csv(selenium_file)

            selenium_data.to_sql(
                "dakar_selenium_cars",
                conn,
                if_exists="replace",
                index=False
            )

            print("Selenium records:", len(selenium_data))
        else:
            print("Selenium CSV file not found.")

        print("Dakar records:", len(dakar))
        print("Gaaraas records:", len(gaaraas))
        print("Database updated successfully!")

    finally:
        conn.close()


if __name__ == "__main__":
    import_csv_to_database()
