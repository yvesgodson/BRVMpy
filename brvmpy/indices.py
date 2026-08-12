"""
BRVMpy Indices Scraper
Scrapes market indices data from BRVM.
"""

from datetime import datetime

import pandas as pd
from selenium.webdriver.common.by import By

from brvmpy.scraper import BRVMScraper


def get_indices():
    """
    Scrape BRVM market indices.

    Returns a DataFrame with:
    - INDEX_NAME
    - PREVIOUS_CLOSE
    - CLOSING
    - CHANGE_PERCENT
    - YTD_CHANGE_PERCENT
    - UPDATE_DATE
    - ID
    """
    url = "https://www.brvm.org/en/indices"

    columns = [
        "INDEX_NAME",
        "PREVIOUS_CLOSE",
        "CLOSING",
        "CHANGE_PERCENT",
        "YTD_CHANGE_PERCENT",
    ]

    records = []

    with BRVMScraper() as scraper:
        if not scraper.load_page(url):
            return pd.DataFrame(columns=columns)

        # La page contient plusieurs tableaux.
        # On ne conserve que ceux dont l'en-tête correspond aux indices BRVM.
        tables = scraper.driver.find_elements(By.TAG_NAME, "table")

        for table in tables:
            headers = [
                header.text.strip()
                for header in table.find_elements(By.CSS_SELECTOR, "thead th")
            ]

            header_text = " ".join(headers).lower()

            is_indices_table = (
                len(headers) == 5
                and "name" in headers[0].lower()
                and "previous" in header_text
                and "closing" in header_text
                and "change" in header_text
                and "year" in header_text
            )

            if not is_indices_table:
                continue

            rows = table.find_elements(By.CSS_SELECTOR, "tbody tr")

            for row in rows:
                values = [
                    cell.text.strip()
                    for cell in row.find_elements(By.TAG_NAME, "td")
                ]

                # Ignore les lignes incomplètes ou qui ne sont pas des indices.
                if len(values) == 5 and any(values):
                    records.append(values)

    if not records:
        print("No indices data found on the BRVM page.")
        return pd.DataFrame(columns=columns)

    df = pd.DataFrame(records, columns=columns)

    # Conversion des colonnes numériques :
    # "235,53" devient 235.53, "1,70%" devient 1.70.
    numeric_columns = [
        "PREVIOUS_CLOSE",
        "CLOSING",
        "CHANGE_PERCENT",
        "YTD_CHANGE_PERCENT",
    ]

    for column in numeric_columns:
        cleaned = (
            df[column]
            .astype(str)
            .str.replace(r"[\s\u00A0]+", "", regex=True)
            .str.replace("%", "", regex=False)
            .str.replace("+", "", regex=False)
            .str.replace(",", ".", regex=False)
        )
        df[column] = pd.to_numeric(cleaned, errors="coerce")

    # Métadonnées
    today = datetime.now().strftime("%Y-%m-%d")
    df["UPDATE_DATE"] = today
    df["ID"] = (
        df["INDEX_NAME"]
        .str.replace(r"\s+", "_", regex=True)
        + "-"
        + today
    )

    return df


if __name__ == "__main__":
    print("Scraping BRVM indices...")
    df = get_indices()
    print(f"\nFound {len(df)} indices")
    print(df)