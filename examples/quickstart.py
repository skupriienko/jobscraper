"""Runnable offline quickstart for jobscraper."""

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import jobscraper  # noqa: E402


def main() -> None:
    sample_html = """
    <div class="vacancy">
      <a class="vt" href="https://jobs.dou.ua/companies/example/vacancies/1/">Python Developer</a>
      <a class="company" href="https://jobs.dou.ua/companies/example/">Example UA</a>
    </div>
    """
    df = jobscraper.parse_dou_html(sample_html, timestamp="08-12-2026_12-00")
    print(df.to_string(index=False))


if __name__ == "__main__":
    main()
