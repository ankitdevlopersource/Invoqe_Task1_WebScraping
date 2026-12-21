"""
Invoqe Data Analytics Internship - Task 1: Data Collection & Web Scraping
Target: https://books.toscrape.com/ (Public scraping sandbox)
Features: Multi-page pagination, BeautifulSoup HTML parsing, data cleaning,
          validation, CSV export, and summary chart generation.
"""
import os
import re
import time
import requests
from bs4 import BeautifulSoup
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

BASE_URL = "https://books.toscrape.com/catalogue/page-{}.html"
RATING_MAP = {"One": 1, "Two": 2, "Three": 3, "Four": 4, "Five": 5}
HEADERS = {"User-Agent": "Mozilla/5.0 (compatible; InvoqeInternBot/1.0)"}

def scrape_books(pages=5):
    records = []
    for page in range(1, pages + 1):
        url = BASE_URL.format(page)
        print(f"Scraping page {page}/{pages}: {url}")
        resp = requests.get(url, headers=HEADERS, timeout=15)
        resp.raise_for_status()
        soup = BeautifulSoup(resp.text, "html.parser")

        articles = soup.select("article.product_pod")
        for art in articles:
            title = art.h3.a["title"].strip()
            raw_price = art.select_one("p.price_color").get_text(strip=True)
            price_gbp = float(re.sub(r"[^0-9.]", "", raw_price))
            rating_cls = art.select_one("p.star-rating")["class"]
            rating_text = next((c for c in rating_cls if c in RATING_MAP), "Three")
            avail = art.select_one("p.instock.availability").get_text(strip=True)
            href = art.h3.a["href"].lstrip("./")
            records.append({
                "page_number": page,
                "title": title,
                "price_gbp": price_gbp,
                "rating_text": rating_text,
                "rating_numeric": RATING_MAP[rating_text],
                "availability": avail,
                "product_url": f"https://books.toscrape.com/catalogue/{href}"
            })
        time.sleep(0.5)  # Polite delay
    return pd.DataFrame(records)

def clean_and_validate(df):
    df = df.drop_duplicates(subset=["title"]).copy()
    assert (df["price_gbp"] > 0).all(), "Validation failed: non-positive price found"
    assert df["rating_numeric"].between(1, 5).all(), "Validation failed: rating out of range"
    df["price_tier"] = pd.cut(
        df["price_gbp"],
        bins=[0, 20, 35, 50, 100],
        labels=["Budget (<£20)", "Mid (£20-£35)", "Premium (£35-£50)", "Luxury (>£50)"]
    )
    return df

def plot_summary(df):
    os.makedirs("charts", exist_ok=True)
    sns.set_theme(style="whitegrid", palette="muted")

    fig, ax = plt.subplots(figsize=(8, 4.4))
    sns.histplot(df["price_gbp"], bins=16, kde=True, color="#0f766e", ax=ax)
    ax.axvline(df["price_gbp"].mean(), color="#dc2626", linestyle="--",
               label=f"Mean: £{df['price_gbp'].mean():.2f}")
    ax.set_title("Scraped Book Price Distribution", fontsize=13, fontweight="bold")
    ax.set_xlabel("Price (GBP £)")
    ax.legend()
    fig.savefig("charts/price_distribution.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

    rat_counts = df["rating_numeric"].value_counts().sort_index()
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.bar([f"{k} ★" for k in rat_counts.index], rat_counts.values, color="#1f4e78")
    ax.set_title("Book Rating Distribution (1 to 5 Stars)", fontsize=13, fontweight="bold")
    ax.set_ylabel("Number of Books")
    fig.savefig("charts/rating_distribution.png", dpi=150, bbox_inches="tight")
    plt.close(fig)

if __name__ == "__main__":
    raw_df = scrape_books(pages=5)
    raw_df.to_csv("books_scraped_raw.csv", index=False)
    clean_df = clean_and_validate(raw_df)
    clean_df.to_csv("books_scraped_cleaned.csv", index=False)
    plot_summary(clean_df)
    print(f"Done! Scraped & validated {len(clean_df)} books.")
