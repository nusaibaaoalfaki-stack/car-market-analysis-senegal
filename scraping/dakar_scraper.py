
import csv
import os
import re
import time

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
from selenium.common.exceptions import WebDriverException

START_URL = "https://dakar-auto.com/senegal/voitures-4"
OUTPUT_FILE = "data/raw/dakar_selenium_data.csv"

os.makedirs("data/raw", exist_ok=True)

options = Options()
options.add_argument("--start-maximized")
options.page_load_strategy = "eager"

driver = webdriver.Chrome(options=options)
driver.set_page_load_timeout(35)

def get_value(pattern, text):
    match = re.search(pattern, text, re.IGNORECASE)
    return match.group(1).strip() if match else ""

try:
    driver.get(START_URL)
    time.sleep(5)

    links = driver.find_elements(By.TAG_NAME, "a")
    car_links = []

    for link in links:
        href = link.get_attribute("href")

        if (
            href
            and "dakar-auto.com/senegal/voitures/" in href
            and "annonce-" in href
            and href not in car_links
        ):
            car_links.append(href)

    print("Car listing links found:", len(car_links))

    fields = [
        "reference", "title", "year", "price",
        "mileage", "transmission", "fuel_type", "url"
    ]

    file_exists = os.path.exists(OUTPUT_FILE)

    with open(
        OUTPUT_FILE, "a",
        newline="", encoding="utf-8-sig"
    ) as file:

        writer = csv.DictWriter(file, fieldnames=fields)

        if not file_exists or os.path.getsize(OUTPUT_FILE) == 0:
            writer.writeheader()

        for index, url in enumerate(car_links, start=1):
            try:
                driver.get(url)
                time.sleep(2)

                text = driver.find_element(
                    By.TAG_NAME, "body"
                ).text

                title = driver.title

                price = get_value(
                    r"([\d\s\u202f]+)\s*F CFA", text
                )
                mileage = get_value(
                    r"([\d\s]+)\s*km", text
                )
                year = get_value(
                    r"Année:\s*(\d{4})", text
                )
                reference = get_value(
                    r"Ref\.:\s*(\d+)", text
                )

                brand_model = (
                    title.split(" - ")[1]
                    if " - " in title else title
                )

                transmission = ""
                fuel = ""

                if "Automatique" in text:
                    transmission = "Automatique"
                elif "Manuelle" in text:
                    transmission = "Manuelle"

                if "Diesel" in text:
                    fuel = "Diesel"
                elif "Essence" in text:
                    fuel = "Essence"
                elif "Hybride" in text:
                    fuel = "Hybride"
                elif "Electrique" in text:
                    fuel = "Electrique"

                writer.writerow({
                    "reference": reference,
                    "title": brand_model,
                    "year": year,
                    "price": price.replace(" ", ""),
                    "mileage": mileage.replace(" ", ""),
                    "transmission": transmission,
                    "fuel_type": fuel,
                    "url": url
                })

                file.flush()
                print(f"Scraped {index}/{len(car_links)}")

            except Exception as error:
                print(f"Skipped {index}: {error}")

                try:
                    driver.quit()
                except Exception:
                    pass

                driver = webdriver.Chrome(options=options)
                driver.set_page_load_timeout(35)

    print("\nScraping finished.")
    print("Saved to:", OUTPUT_FILE)

finally:
    try:
        driver.quit()
    except Exception:
        pass
