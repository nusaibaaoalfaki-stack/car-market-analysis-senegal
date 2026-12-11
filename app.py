
import streamlit as st
import pandas as pd
import sqlite3
import os

# -----------------------------
# Page configuration
# -----------------------------
st.set_page_config(
    page_title="Car Listings Data Collection and Analysis",
    page_icon="🚗",
    layout="wide"
)

DB_PATH = "database/cars.db"

# -----------------------------
# Load data from database
# -----------------------------
@st.cache_data
def load_data():
    if not os.path.exists(DB_PATH):
        return pd.DataFrame(), pd.DataFrame(), pd.DataFrame()

    conn = sqlite3.connect(DB_PATH)

    try:
        dakar = pd.read_sql_query(
            "SELECT * FROM dakar_cars", conn
        )
        gaaraas = pd.read_sql_query(
            "SELECT * FROM gaaraas_cars", conn
        )
        selenium = pd.read_sql_query(
            "SELECT * FROM dakar_selenium_cars", conn
        )
    except Exception as e:
        st.error(f"Database error: {e}")
        dakar = pd.DataFrame()
        gaaraas = pd.DataFrame()
        selenium = pd.DataFrame()
    finally:
        conn.close()

    return dakar, gaaraas, selenium


dakar, gaaraas, selenium = load_data()

# -----------------------------
# Sidebar navigation
# -----------------------------
st.sidebar.title("🚗 Car Market Analysis")

page = st.sidebar.radio(
    "Navigation",
    [
        "Home",
        "Scraping Results",
        "Download Raw Data",
        "Dashboard",
        "Evaluation Forms"
    ]
)

# -----------------------------
# Home
# -----------------------------
if page == "Home":

    st.title("Car Listings Data Collection and Analysis")

    st.write(
        "This application collects and analyzes car listings "
        "from Dakar-Auto and Gaaraas in Senegal."
    )

    col1, col2, col3 = st.columns(3)

    col1.metric("Dakar-Auto", f"{len(dakar):,}")
    col2.metric("Gaaraas", f"{len(gaaraas):,}")
    col3.metric("Selenium", f"{len(selenium):,}")

    st.subheader("Project Overview")

    st.write("""
    The application provides:
    - Car listing data collection.
    - Raw data downloads.
    - Data visualization and analysis.
    - Evaluation forms for user feedback.
    """)

# -----------------------------
# Scraping Results
# -----------------------------
elif page == "Scraping Results":

    st.title("Scraping Results")

    st.write(
        "Car listings collected using Selenium from Dakar-Auto."
    )

    if not selenium.empty:

        st.success(
            f"Successfully loaded {len(selenium)} car listings."
        )

        st.dataframe(
            selenium,
            use_container_width=True
        )

        csv = selenium.to_csv(index=False).encode("utf-8")

        st.download_button(
            label="Download Selenium Data",
            data=csv,
            file_name="dakar_selenium_data.csv",
            mime="text/csv"
        )

    else:
        st.warning("No Selenium data available.")

# -----------------------------
# Download Raw Data
# -----------------------------
elif page == "Download Raw Data":

    st.title("Download Raw Data")

    files = {
        "Dakar-Auto": "data/raw/dakar.csv",
        "Gaaraas": "data/raw/gaaraas-com.csv",
        "Dakar Selenium": "data/raw/dakar_selenium_data.csv"
    }

    for name, path in files.items():

        st.subheader(name)

        if os.path.exists(path):

            with open(path, "rb") as file:
                st.download_button(
                    label=f"Download {name} CSV",
                    data=file.read(),
                    file_name=os.path.basename(path),
                    mime="text/csv",
                    key=name
                )

        else:
            st.warning(f"File not found: {path}")

# -----------------------------
# Dashboard
# -----------------------------
elif page == "Dashboard":

    st.title("Dashboard")

    source = st.selectbox(
        "Select Data Source",
        ["Dakar-Auto", "Gaaraas", "Dakar Selenium"]
    )

    if source == "Dakar-Auto":
        df = dakar

    elif source == "Gaaraas":
        df = gaaraas

    else:
        df = selenium

    if not df.empty:

        # Find price and mileage columns
        price_col = next(
            (c for c in df.columns if c.lower() == "price"),
            None
        )

        mileage_col = next(
            (c for c in df.columns if c.lower() == "mileage"),
            None
        )

        # Convert values to numeric
        if price_col:
            df[price_col] = pd.to_numeric(
                df[price_col].astype(str).str.replace(
                    r"[^0-9.]", "", regex=True
                ),
                errors="coerce"
            )

        if mileage_col:
            df[mileage_col] = pd.to_numeric(
                df[mileage_col].astype(str).str.replace(
                    r"[^0-9.]", "", regex=True
                ),
                errors="coerce"
            )

        # Metrics
        total_cars = len(df)

        avg_price = (
            df[price_col].mean()
            if price_col and df[price_col].notna().any()
            else None
        )

        avg_mileage = (
            df[mileage_col].mean()
            if mileage_col and df[mileage_col].notna().any()
            else None
        )

        col1, col2, col3 = st.columns(3)

        col1.metric("Total Cars", f"{total_cars:,}")

        col2.metric(
            "Average Price",
            f"{avg_price:,.0f} FCFA"
            if avg_price is not None else "N/A"
        )

        col3.metric(
            "Average Mileage",
            f"{avg_mileage:,.0f} km"
            if avg_mileage is not None else "N/A"
        )

        st.subheader("Car Listings Table")
        st.dataframe(df, use_container_width=True)

        if price_col and df[price_col].notna().any():

            st.subheader("Price Distribution")

            st.bar_chart(
                df[price_col].dropna().reset_index(drop=True)
            )

        if mileage_col and df[mileage_col].notna().any():

            st.subheader("Mileage Distribution")

            st.line_chart(
                df[mileage_col].dropna().reset_index(drop=True)
            )

        csv = df.to_csv(index=False).encode("utf-8")

        st.download_button(
            "Download Dashboard Data",
            data=csv,
            file_name="dashboard_data.csv",
            mime="text/csv"
        )

    else:
        st.warning("No data available for this source.")

# -----------------------------
# Evaluation Forms
# -----------------------------
elif page == "Evaluation Forms":

    st.title("Evaluation Forms")

    st.write(
        "Use these forms to evaluate the application "
        "and provide feedback."
    )

    st.subheader("Google Forms")

    st.write(
        "Please use the following form to submit your feedback."
    )

    st.link_button(
        "Open Google Evaluation Form",
        "https://docs.google.com/forms/d/e/1FAIpQLSf7iKqHndQOTRm7C6upEtv7kmlhkOQlIcQmq87BDBIg9IhDvQ/viewform?usp=publish-editor"
    )

    st.subheader("KoboToolbox")
    st.link_button(
            "The KoboToolbox evaluation form link",
            "https://ee.kobotoolbox.org/x/CnTDGyTq"
        )

    

# -----------------------------
# Footer
# -----------------------------
st.sidebar.markdown("---")
st.sidebar.caption("Car Market Analysis Project - Senegal")
