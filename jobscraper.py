"""Scrape and normalize Python job vacancies from Ukrainian job boards."""

from __future__ import annotations

from pathlib import Path

import pandas as pd
from bs4 import BeautifulSoup

from func import cleaning_raw_text, create_csv, create_timestamp, url_request

SITE_DOU = "https://jobs.dou.ua"
DOU_URL = f"{SITE_DOU}/vacancies/?city=%D0%9A%D0%B8%D1%97%D0%B2&category=Python&exp=0-1"
SITE_INDEED = "https://ua.indeed.com"


def load_ukrainian_stopwords(path: str | Path = "stopwords_ua.txt") -> list[str]:
    """Load Ukrainian stopwords from ``path`` as a clean list of strings."""
    file_path = Path(path)
    if not file_path.exists():
        return []
    return [
        line.strip()
        for line in file_path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]


def parse_dou_html(
    html: str,
    *,
    site_url: str = SITE_DOU,
    timestamp: str | None = None,
) -> pd.DataFrame:
    """Parse ``jobs.dou.ua`` vacancy cards from HTML into a pandas DataFrame."""
    soup = BeautifulSoup(html, "lxml")
    ts = timestamp or create_timestamp()
    rows: list[dict[str, str]] = []
    for card in soup.find_all("div", {"class": "vacancy"}):
        title_el = card.find("a", {"class": "vt"}, href=True)
        company_el = card.find("a", {"class": "company"})
        if title_el is None:
            continue
        rows.append(
            {
                "job": title_el.get_text(strip=True),
                "company": company_el.get_text(strip=True) if company_el else "",
                "time": ts,
                "site": site_url,
                "url": str(title_el["href"]),
            }
        )
    return pd.DataFrame(rows, columns=["job", "company", "time", "site", "url"])


def dou_jobs(url: str = DOU_URL) -> pd.DataFrame:
    """Fetch and parse ``jobs.dou.ua`` vacancies for ``url``."""
    data_resp = url_request(url)
    return parse_dou_html(data_resp)


def create_headless_chrome_driver(chromedriver_path: str = "chromedriver"):
    """Create a headless Selenium Chrome driver (Selenium 4+ compatible)."""
    from selenium import webdriver  # type: ignore[import-not-found]

    chrome_options = webdriver.ChromeOptions()
    chrome_options.add_argument("--headless")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")
    service = webdriver.ChromeService(executable_path=chromedriver_path)
    return webdriver.Chrome(service=service, options=chrome_options)


def scrape_indeed_cards(driver, url: str) -> pd.DataFrame:
    """Scrape Indeed job cards using Selenium 4 ``By.XPATH`` locators."""
    from selenium.webdriver.common.by import By  # type: ignore[import-not-found]

    driver.get(url)
    driver.implicitly_wait(3)
    rows: list[dict[str, str]] = []
    for card in driver.find_elements(By.XPATH, '//div[contains(@class,"clickcard")]'):
        title_el = card.find_element(By.XPATH, './/h2[@class="title"]//a')
        company_el = card.find_element(By.XPATH, './/span[@class="company"]')
        rows.append(
            {
                "job": title_el.text.strip(),
                "company": company_el.text.strip(),
                "url": title_el.get_attribute("href") or "",
                "site": SITE_INDEED,
                "time": create_timestamp(),
            }
        )
    return pd.DataFrame(rows, columns=["job", "company", "time", "site", "url"])


def clean_job_descriptions(descriptions: list[str]) -> list[str]:
    """Clean raw scraped job descriptions."""
    return [cleaning_raw_text(desc) for desc in descriptions]


def main(output_dir: str | Path = "result_csv") -> Path:
    """Fetch DOU Python vacancies and save them to a timestamped CSV."""
    df = dou_jobs(DOU_URL)
    return create_csv(df, "douua_jobs", output_dir=output_dir)


if __name__ == "__main__":
    main()
