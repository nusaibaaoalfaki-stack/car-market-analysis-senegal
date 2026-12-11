
# Car Listings Data Collection and Analysis

## 1. Project Overview

This project collects, cleans, stores, and analyzes used car listing data from two Senegalese websites:

- Dakar-Auto
- Gaaraas

The goal is to explore the Senegalese used-car market through data collection, data cleaning, visualization, and analysis.

## 2. Data Sources

### Dakar-Auto
- Raw dataset: 55,248 records
- Data collected using Web Scraper.
- Additional Selenium test dataset: 20 records.

### Gaaraas
- Raw dataset: 245 records
- Data collected using Web Scraper.

## 3. Technologies Used

- Python
- Pandas
- Selenium
- Streamlit
- SQLite
- SQL
- Web Scraper Chrome Extension
- Matplotlib / Streamlit Charts

## 4. Project Structure

```text
car_market_project/
│
├── app.py
├── database.py
├── requirements.txt
├── README.md
│
├── scraping/
│   └── dakar_scraper.py
│
├── cleaning/
│   └── clean_data.py
│
├── data/
│   ├── raw/
│   └── cleaned/
│
└── database/
    └── cars.db
```

## 5. Data Cleaning

The cleaning process includes:

- Removing duplicate records.
- Standardizing column names.
- Converting price and mileage into numeric values.
- Identifying missing values.
- Saving cleaned datasets as CSV files.

## 6. Database

The project uses SQLite to store the datasets.

Database tables:

- dakar_cars
- gaaraas_cars
- dakar_selenium_cars

## 7. Application Features

The Streamlit application includes:

1. Home: Overview of collected datasets.
2. Scraping Results: Displays Selenium results.
3. Download Raw Data: Downloads the original CSV files.
4. Dashboard: Displays statistics and visualizations.
5. Evaluation Forms: Provides a Google Forms feedback link.

## 8. How to Run the Project

Activate the virtual environment:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

Run the application:

```powershell
python -m streamlit run app.py
```

Open the local URL displayed in the terminal.

## 9. Evaluation Form

Google Forms:

https://forms.gle/VNo4EQYhiwsmvYP6A

## 10. Project Limitations

- Selenium Dakar collection currently covers a test sample of 20 listings.
- Multi-page automated scraping is not yet fully implemented.
- The Gaaraas Selenium scraper is not yet implemented.
- KoboToolbox evaluation link is not yet configured.

## 11. Conclusion

This project demonstrates the use of web data collection, data cleaning, SQL database management, and interactive dashboards to explore car listings in Senegal.
