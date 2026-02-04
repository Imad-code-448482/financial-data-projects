'''Web Scraping Prep – Initial Templates

Since we might be doing a scraping task, I put together two small starter
templates: one for static pages (Requests + BeautifulSoup) and one for pages
that load content dynamically (Selenium).'''


#Template
import requests
from bs4 import BeautifulSoup
import pandas as pd
import time


def fetch_page(url):
    """
    Loads a webpage using a basic browser User-Agent.
    Many sites block unknown bots, so this helps avoid errors.
    """
    headers = {
        "User-Agent":
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
            "(KHTML, like Gecko) Chrome/120.0 Safari/537.36"
    }

    for attempt in range(3):
        try:
            response = requests.get(url, headers=headers, timeout=10)
            response.raise_for_status()
            return response.text
        except Exception as e:
            print(f"Attempt {attempt+1} failed: {e}")
            time.sleep(1)

    return None


def parse_page(html):
    """
    Very basic universal parser.
    - Extracts all text blocks
    - Extracts all links
    - Does not assume any specific structure
    """

    soup = BeautifulSoup(html, "html.parser")

    data = []

    # Extract all links (<a> tags) and associated text
    for tag in soup.find_all("a"):
        text = tag.get_text(strip=True)
        href = tag.get("href")

        # Ignore empty results
        if not text and not href:
            continue

        data.append({
            "Text": text if text else None,
            "Link": href if href else None
        })

    return pd.DataFrame(data)


def scrape(url):
    html = fetch_page(url)

    if html is None:
        print("Could not load the page.")
        return None

    df = parse_page(html)
    return df


# --------------------------
# Example usage
# --------------------------

URL = "https://openlibrary.org/"
df = scrape(URL)

print(df)

if df is not None:
    df.to_excel("results.xlsx", index=False)
    print("Saved results.xlsx")


