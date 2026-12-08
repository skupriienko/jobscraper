"""Offline unit tests for jobscraper."""

from __future__ import annotations

from pathlib import Path
from unittest.mock import patch

import jobscraper
import func

REPO_ROOT = Path(__file__).resolve().parent.parent

SAMPLE_DOU_HTML = """
<html><body>
  <div class="vacancy">
    <a class="vt" href="https://jobs.dou.ua/companies/acme/vacancies/12345/">Junior Python Developer</a>
    <a class="company" href="https://jobs.dou.ua/companies/acme/">Acme Corp</a>
  </div>
  <div class="vacancy">
    <a class="vt" href="https://jobs.dou.ua/companies/beta/vacancies/67890/">Python Data Engineer</a>
    <a class="company" href="https://jobs.dou.ua/companies/beta/">Beta Labs</a>
  </div>
</body></html>
"""


def test_parse_dou_html_extracts_vacancies() -> None:
    df = jobscraper.parse_dou_html(SAMPLE_DOU_HTML, timestamp="08-12-2026_12-00")
    assert len(df) == 2
    assert df.loc[0, "job"] == "Junior Python Developer"
    assert df.loc[0, "company"] == "Acme Corp"
    assert df.loc[1, "url"] == "https://jobs.dou.ua/companies/beta/vacancies/67890/"


def test_parse_dou_html_handles_empty_page() -> None:
    df = jobscraper.parse_dou_html("<html><body></body></html>")
    assert df.empty
    assert list(df.columns) == ["job", "company", "time", "site", "url"]


def test_load_ukrainian_stopwords() -> None:
    sw = jobscraper.load_ukrainian_stopwords(REPO_ROOT / "stopwords_ua.txt")
    assert len(sw) > 100


def test_main_with_mocked_url_request(tmp_path: Path) -> None:
    with patch("jobscraper.url_request", return_value=SAMPLE_DOU_HTML):
        out_csv = jobscraper.main(output_dir=tmp_path)
    assert out_csv.exists()
    assert out_csv.name.startswith("douua_jobs_")
    assert func.cleaning_raw_text("a---b\n\nc") == "a-bc"
