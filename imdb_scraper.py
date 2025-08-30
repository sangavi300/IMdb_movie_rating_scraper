import time
import os
import pandas as pd
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager

def scrape_imdb_top_250(headless=True, output_file="data/imdb_top_250.csv"):
    """Scrape IMDb Top 250 movies and save details to CSV"""

    # Chrome options
    options = webdriver.ChromeOptions()
    if headless:
        options.add_argument("--headless=new")  # modern headless mode
        options.add_argument("--disable-gpu")
        options.add_argument("--no-sandbox")
        options.add_experimental_option('excludeSwitches', ['enable-logging'])

    # Start driver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)

    try:
        url = "https://www.imdb.com/chart/top/"
        driver.get(url)
        time.sleep(3)  # wait for page to load

        # Extract movie rows
        movies = driver.find_elements(By.CSS_SELECTOR, "tbody.lister-list tr")

        data = []
        for movie in movies:
            rank = movie.find_element(By.CSS_SELECTOR, "td.titleColumn").text.split("\n")[0].split(".")[0].strip()
            title = movie.find_element(By.CSS_SELECTOR, "td.titleColumn a").text
            year = movie.find_element(By.CSS_SELECTOR, "td.titleColumn span.secondaryInfo").text.strip("()")
            rating = movie.find_element(By.CSS_SELECTOR, "td.ratingColumn strong").text

            data.append({
                "Rank": int(rank),
                "Title": title,
                "Year": int(year),
                "IMDb Rating": float(rating)
            })

        # Ensure output folder exists
        os.makedirs(os.path.dirname(output_file), exist_ok=True)

        # Save to CSV
        df = pd.DataFrame(data)
        df.to_csv(output_file, index=False, encoding="utf-8")
        print(f"✅ Data saved to {output_file}")

    finally:
        driver.quit()


if __name__ == "__main__":
    # Run in headless mode by default
    scrape_imdb_top_250(headless=True)
