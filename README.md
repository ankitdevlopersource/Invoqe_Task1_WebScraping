![Invoqe Task 1 Web Scraping Banner](./banner_task1_scraping.png)

# Invoqe_Task1_WebScraping

**Invoqe Data Analytics Internship — Task 1: Data Collection & Web Scraping**

## Overview
Automated multi-page Python web scraper built with **Requests** and **BeautifulSoup4** targeting `books.toscrape.com` (public scraping sandbox). Collects 100 book listings across 5 paginated pages, validates prices and ratings, exports both raw and cleaned CSVs, and generates exploratory visualizations.

## Bonus Features Included
- Multi-page **pagination handling** (5 pages)
- **Data validation** (`assert` checks on price positivity and rating bounds)
- **Polite rate-limiting** (`time.sleep(0.5)`) and custom `User-Agent`
- Automated **price tiering** and summary **charts**

## Files Included
- `scraper.py` — Full scraping, validation & plotting pipeline
- `books_scraped_raw.csv` — Raw scraped output (100 rows)
- `books_scraped_cleaned.csv` — Validated dataset with `price_tier`
- `charts/price_distribution.png`
- `charts/avg_price_by_category.png`
- `charts/rating_distribution.png`
- `banner_task1_scraping.png` — Repository cover banner
- `requirements.txt`

## How to Run
```bash
pip install -r requirements.txt
python scraper.py
```

## Key Stats
- **Total Records:** 100 books across 5 pages and 10 categories
- **Average Price:** £36.01
- **Min / Max Price:** £10.56 / £59.71
