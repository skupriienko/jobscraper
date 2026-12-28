# Competitive Research: jobscraper

**Document Type:** Python Job-Board Scraping & Parsing Ecosystem Analysis  
**Target System:** `jobscraper` — heritage Python repository parsing `jobs.dou.ua` vacancy cards (with optional Selenium 4 support for `ua.indeed.com`), bundling `stopwords_ua.txt`, and exporting UTF-8 CSV snapshots.

---

## 1. Executive Summary

Python developers building job-market scrapers choose between **specialized multi-board aggregators** (**`JobSpy`**), **high-scale async crawling frameworks** (**`Scrapy`**), **full browser automation drivers** (**`Playwright`**), and **lightweight HTML parsers** (**`BeautifulSoup`**).

`jobscraper` occupies a preserved **heritage regional niche**: tailored directly to Ukrainian tech board **`jobs.dou.ua`** markup with bundled Ukrainian stopwords (`stopwords_ua.txt`), offline HTML fixture testing (`parse_dou_html`), and simple `pandas.DataFrame` CSV export.

---

## 2. Key Research Findings

1. **`JobSpy` (`python-jobspy`) simplifies multi-board scraping across LinkedIn, Indeed, Glassdoor, and ZipRecruiter.** Returning unified DataFrames from a single function call, it saves setup time—though anti-bot defenses require frequent upstream maintenance.
   - Source: https://github.com/speedyapply/JobSpy
2. **`Scrapy` (~45k+ GitHub stars ecosystem) leads asynchronous large-scale crawling.** Built on Twisted, it handles retries, throttling, and item pipelines cleanly across thousands of pages, though JavaScript SPAs require `scrapy-playwright`.
   - Source: https://github.com/scrapy/scrapy
3. **`Playwright` (Python, ~15k+ stars) replaces fragile Selenium setups for JS-heavy boards.** With built-in auto-waiting and Chromium/Firefox/WebKit drivers, it handles infinite scroll and dynamic AJAX cards more reliably than legacy Chromedriver binaries.
   - Source: https://github.com/microsoft/playwright-python
4. **`BeautifulSoup` (`bs4`) remains the simplest pure HTML parser.** It pairs naturally with `requests`/`httpx` or offline HTML fixtures, exactly as `parse_dou_html()` demonstrates.
   - Source: https://www.crummy.com/software/BeautifulSoup/
5. **Regional boards like `jobs.dou.ua` expose clean server-rendered HTML cards.** Lightweight CSS selectors (`.vacancy`, `a.vt`, `a.company`) remain far faster and simpler than full headless browser stacks when scraping static listings.
   - Source: https://jobs.dou.ua/
6. **Ukrainian text normalization benefits from curated domain stopwords.** Bundling `stopwords_ua.txt` directly inside the repo keeps offline analysis reproducible without external corpus downloads.
   - Source: https://docs.python.org/3/library/csv.html

---

## 3. Competitor Profiles

### 3.1 `JobSpy` (`speedyapply/JobSpy`)

- **Architecture:** Multi-board Python scraper aggregating LinkedIn, Indeed, Glassdoor, and ZipRecruiter into unified DataFrames.
- **Strengths:** Fast out-of-the-box multi-board schema unification.
- **Gaps vs `jobscraper`:** Does not target `jobs.dou.ua` or bundle Ukrainian stopwords (`stopwords_ua.txt`).
- **Source:** https://github.com/speedyapply/JobSpy

### 3.2 `Scrapy` (`scrapy/scrapy`)

- **Architecture:** Asynchronous Twisted-based crawling framework with spiders, middlewares, and item pipelines.
- **Strengths:** High throughput, built-in throttling/retries, and large ecosystem (~45k+ stars).
- **Gaps vs `jobscraper`:** Higher setup complexity for single-board heritage scripts.
- **Source:** https://github.com/scrapy/scrapy

### 3.3 `Playwright` (`microsoft/playwright-python`)

- **Architecture:** Cross-browser automation engine supporting Chromium, Firefox, and WebKit with auto-waiting.
- **Strengths:** Reliable handling of dynamic SPAs and infinite scrolling (~15k+ stars).
- **Gaps vs `jobscraper`:** Heavy browser resource usage compared to static `BeautifulSoup` parsing on server-rendered HTML.
- **Source:** https://github.com/microsoft/playwright-python

### 3.4 `BeautifulSoup` (`bs4`)

- **Architecture:** Pure HTML/XML parse-tree library.
- **Strengths:** Minimal learning curve and forgiving markup parsing.
- **Gaps vs `jobscraper`:** Library primitive only—`jobscraper` layers DOU selectors, UA stopwords, and CSV export on top.
- **Source:** https://www.crummy.com/software/BeautifulSoup/

---

## 4. Multi-Dimensional Comparison Matrix

| Dimension | `jobscraper` | `JobSpy` | `Scrapy` | `Playwright` | `BeautifulSoup` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **`jobs.dou.ua` built-in selectors** | Yes | No | Custom | Custom | Custom |
| **Bundled UA stopwords** | Yes | No | No | No | No |
| **Multi-board international** | Limited | Built-in | Custom | Custom | Custom |
| **Native JS rendering** | Opt. Selenium 4 | Partial | Plugin req. | Built-in | No |
| **High-scale async crawling** | No | Moderate | Built-in | Moderate | No |
| **Offline HTML fixture demo** | Built-in | No | Manual | Manual | Yes |
| **CSV / DataFrame export** | Built-in | Built-in | Pipelines | Custom | Custom |
| **Learning curve** | Low | Low | High | Moderate | Low |

---

## 5. When Competitors Are Strictly Superior

- Choose **`JobSpy`** when aggregating listings across global boards (LinkedIn, Indeed, Glassdoor, ZipRecruiter) with one unified API.
- Choose **`Scrapy`** when crawling thousands of company career portals asynchronously with retry and throttling pipelines.
- Choose **`Playwright`** when automating modern JavaScript-heavy SPAs instead of legacy Selenium Chromedriver binaries.
- Choose **`BeautifulSoup`** directly when building a new custom parser from scratch.

---

## 6. Verified Primary Sources

- https://github.com/speedyapply/JobSpy
- https://github.com/scrapy/scrapy
- https://github.com/microsoft/playwright-python
- https://www.crummy.com/software/BeautifulSoup/
- https://jobs.dou.ua/
- https://docs.python.org/3/library/csv.html
