# Specification: `jobscraper`

## Purpose
Collect and normalize Python developer job postings from Ukrainian job boards (`jobs.dou.ua`, `ua.indeed.com`) into structured UTF-8 CSV datasets.

## Public API (`jobscraper.py` & `func.py`)
- `parse_dou_html(html: str, *, site_url: str = SITE_DOU, timestamp: str | None = None) -> pd.DataFrame`
- `dou_jobs(url: str = DOU_URL) -> pd.DataFrame`
- `load_ukrainian_stopwords(path: str | Path = "stopwords_ua.txt") -> list[str]`
- `create_headless_chrome_driver(chromedriver_path: str = "chromedriver")`
- `scrape_indeed_cards(driver, url: str) -> pd.DataFrame`
- `main(output_dir: str | Path = "result_csv") -> Path`

## Invariants
1. Importing `jobscraper` or `func` performs zero network I/O and never launches Chrome.
2. Uses Python 3.11+ stdlib `zoneinfo`, `BeautifulSoup.find_all`, and Selenium 4 `By.XPATH` locators.
3. No mutable default arguments in parser helpers; empty HTML returns an empty typed DataFrame.
