# Changelog

All notable changes to this project will be documented in this file.

## [1.0.1] - 2026-12-08

### Fixed
- Guarded scraping, Chrome driver creation, and NLP model loading behind functions and `if __name__ == "__main__":`.
- Fixed mutable default arguments and empty-result `UnboundLocalError` in `parse_dou_html()`.
- Updated `BeautifulSoup.findAll` to `find_all`, `pytz` to `zoneinfo`, and Selenium locators to Selenium 4 `By.XPATH`.

### Added
- Deterministic offline unit tests in `tests/test_jobscraper.py`.
- Runnable offline example in `examples/quickstart.py`.
- `docs/spec.md`, `CHANGELOG.md`, and updated `README.md`.
