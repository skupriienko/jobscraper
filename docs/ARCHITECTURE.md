# Architecture: jobscraper

This document specifies the internal architecture, HTML parsing pipeline, optional Selenium 4 browser automation, Ukrainian stopword normalization, and AIAG-VDA FMEA for the **`jobscraper`** heritage repository.

---

## 1. Architectural Overview

`jobscraper` is a lightweight, heritage Python repository designed to collect and normalize job-vacancy postings from `jobs.dou.ua` (and optionally `ua.indeed.com`), exporting timestamped UTF-8 CSV snapshots for downstream salary, skill, and demand analysis.

---

## 2. End-to-End Scraping & Normalization Pipeline

```text
  +----------------------------+     +----------------------------+
  | jobs.dou.ua HTML           | --> | parse_dou_html()           |
  | (live fetch or fixture)    |     | BeautifulSoup (lxml)       |
  +----------------------------+     | .vacancy, a.vt, a.company  |
                                     +-------------+--------------+
                                                   |
  +----------------------------+                   |
  | ua.indeed.com (optional)   | --> Selenium 4    |
  | create_headless_chrome_    |     scrape_indeed |
  | driver()                   |     _cards()      |
  +----------------------------+                   v
                                     +----------------------------+
                                     | func.cleaning_raw_text() + |
                                     | load_ukrainian_stopwords() |
                                     | (stopwords_ua.txt)         |
                                     +-------------+--------------+
                                                   |
                                                   v
                                     +----------------------------+
                                     | pandas.DataFrame ->        |
                                     | result_csv/douua_jobs_*.csv|
                                     | + stat.py / visual.py      |
                                     +----------------------------+
```

---

## 3. Core Module Responsibilities

| File / Module | Key Symbols / Responsibility |
| :--- | :--- |
| `jobscraper.py` | `parse_dou_html()`, `create_headless_chrome_driver()`, `scrape_indeed_cards()`, CLI entrypoint writing `result_csv/douua_jobs_<timestamp>.csv`. |
| `func.py` | `load_ukrainian_stopwords()`, `cleaning_raw_text()` — normalizes scraped vacancy text using bundled `stopwords_ua.txt`. |
| `stat.py` | Exploratory summary statistics over exported vacancy CSV snapshots. |
| `visual.py` | Visualization helpers generating plots and word clouds (`plots/`, `wordcloud/`). |
| `download_corpora.py` | Optional helper for preparing local text-processing corpora. |
| `examples/quickstart.py` | Offline HTML parsing demonstration requiring no live network or Chrome binary. |

---

## 4. AIAG-VDA Failure Mode & Effects Analysis (FMEA)

| Failure Mode | Potential Effect | Root Cause | Severity | Mitigation | Verification |
| :--- | :--- | :--- | :--- | :--- | :--- |
| Missing Chrome/Chromedriver | Crash on Indeed scrape | Binary mismatch | Medium | Lazy optional Selenium import; offline DOU parser | `examples/quickstart.py` |
| Upstream DOM selector change | Empty DataFrame | `jobs.dou.ua` redesign | Medium | Isolated CSS selectors in `parse_dou_html()` | Fixture unit tests |
| Anti-bot rate limiting | Blocked IP / empty HTML | High request rate | High | Respect rate limits & Terms of Service | Operational guideline |
| Encoding corruption | Garbled Cyrillic text | Non-UTF-8 CSV write | Medium | Explicit UTF-8 CSV export | Output check |

---

## 5. Related Documentation

- [README](../README.md) — overview, quickstart, programmatic usage, and competitive matrix
- [Competitive Research](COMPETITIVE_RESEARCH.md) — comparison vs `JobSpy`, `Scrapy`, `Playwright`, and `BeautifulSoup`
- [Changelog](../CHANGELOG.md) — historical preservation notes

## 6. Operational Constraints

- Heritage repository preserved for educational and archival reference.
- Do not run `create_headless_chrome_driver()` without a matching Chrome/Chromedriver binary.
- Always respect target-site `robots.txt`, rate limits, and Terms of Service.
- Offline HTML parsing (`parse_dou_html`) requires no network access.

## 7. Verification Summary

- Run `python examples/quickstart.py` to verify offline HTML parsing into `pandas.DataFrame`.
- Run `pytest` inside `tests/` to exercise unit tests against bundled fixtures.
