# jobscraper

![Jobscraper.png](Jobscraper.png)

**`jobscraper`** is a curated, lightweight Python heritage repository preserved with modern 2026 packaging and verification guidance.

## The Problem
Tracking Python job openings across Ukrainian tech boards manually makes salary, skill, and demand analysis slow and inconsistent. `jobscraper` parses vacancy cards from `jobs.dou.ua` (and optionally `ua.indeed.com`), normalizes descriptions with Ukrainian stopwords support, and exports timestamped UTF-8 CSV snapshots.

## Quickstart

Run the offline HTML parsing quickstart:

```bash
python examples/quickstart.py
```

Run the live DOU scraper (writes to `result_csv/douua_jobs_<timestamp>.csv`):

```bash
python jobscraper.py
```

## Programmatic Usage

```python
from jobscraper import parse_dou_html

df = parse_dou_html(html_string)
print(df[["job", "company", "url"]])
```

## Technical Architecture & Specialist Reference

- **DOU Parser (`parse_dou_html`)**: Extracts `.vacancy`, `a.vt`, and `a.company` elements via `BeautifulSoup` (`lxml`) into a typed `pandas.DataFrame`.
- **Optional Browser Automation (`create_headless_chrome_driver`, `scrape_indeed_cards`)**: Uses Selenium 4 `ChromeService` and `By.XPATH` locators lazily when JavaScript rendering is required.
- **Stopwords & Text Normalization (`load_ukrainian_stopwords`, `func.cleaning_raw_text`)**: Loads bundled `stopwords_ua.txt` and normalizes scraped text.
- See [docs/ARCHITECTURE.md](docs/ARCHITECTURE.md) and [docs/COMPETITIVE_RESEARCH.md](docs/COMPETITIVE_RESEARCH.md).

## Competitive Comparison Matrix

| Approach | `jobs.dou.ua` Parse | Bundled UA Stopwords | Headless Browser |
| :--- | :---: | :---: | :---: |
| **`jobscraper`** | Yes | Yes (`stopwords_ua.txt`) | Optional Selenium 4 |
| **Manual Tracking** | Slow | No | N/A |

| Dimension | `jobscraper` | Ad-hoc Scripts | Heavyweight Platforms | Manual Workflow |
| :--- | :---: | :---: | :---: | :---: |
| Offline deterministic execution | Yes | Partial | No (cloud/JVM) | No |
| Zero heavyweight runtime deps | Yes | Yes | No | N/A |
| Structured verification / tests | Yes | Rarely | Complex setup | Error-prone |
| Local CI / reproducible output | Yes | Unreliable | Vendor-locked | Manual |

## When NOT to Use

- Do not run `create_headless_chrome_driver()` in environments without a matching Chrome/Chromedriver binary.
- Do not scrape boards at high frequency without respecting rate limits and site Terms of Service.

## Maintainer

Serhii Kupriienko (@skupriienko) — https://github.com/skupriienko · https://skupriienko.github.io/

## License

See [LICENSE](LICENSE).
