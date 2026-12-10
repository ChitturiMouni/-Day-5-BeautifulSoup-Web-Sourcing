"""Reusable BeautifulSoup routines for extracting structural HTML tables."""

from __future__ import annotations

from typing import Optional
from urllib.parse import urlparse

import pandas as pd
import requests
from bs4 import BeautifulSoup


DEFAULT_URL = "https://www.scrapethissite.com/pages/forms/"


class TableScraperError(RuntimeError):
    """Raised when a page cannot be fetched or a table cannot be extracted."""


def fetch_html(url: str, timeout: int = 20) -> str:
    """Download a public HTML page using a descriptive User-Agent."""
    parsed = urlparse(url)
    if parsed.scheme not in {"http", "https"} or not parsed.netloc:
        raise ValueError("Please provide a valid public HTTP or HTTPS URL.")

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (compatible; BeginnerTableResearchBot/1.0; "
            "+https://example.com/bot-info)"
        )
    }
    try:
        response = requests.get(url, headers=headers, timeout=timeout)
        response.raise_for_status()
    except requests.RequestException as exc:
        raise TableScraperError(f"Could not retrieve {url}: {exc}") from exc

    content_type = response.headers.get("Content-Type", "")
    if "html" not in content_type.lower():
        raise TableScraperError(
            f"The URL did not return HTML (Content-Type: {content_type or 'unknown'})."
        )
    return response.text


def extract_tables(html: str, table_id: Optional[str] = None) -> list[pd.DataFrame]:
    """Extract all HTML tables, or only the table matching a given id."""
    soup = BeautifulSoup(html, "html.parser")
    tables = soup.find_all("table", id=table_id) if table_id else soup.find_all("table")

    extracted = []
    for table in tables:
        headers = []
        header_row = table.find("tr")
        if header_row:
            headers = [
                cell.get_text(" ", strip=True)
                for cell in header_row.find_all(["th", "td"], recursive=False)
            ]

        rows = []
        for row in table.find_all("tr"):
            cells = row.find_all(["th", "td"], recursive=False)
            if not cells:
                continue
            values = [cell.get_text(" ", strip=True) for cell in cells]
            if headers and values == headers:
                continue
            rows.append(values)

        if not rows:
            continue

        # Normalize rows so irregular HTML rows do not break DataFrame creation.
        width = max([len(headers)] + [len(row) for row in rows])
        if not headers:
            headers = [f"column_{i + 1}" for i in range(width)]
        headers = (headers + [f"column_{i + 1}" for i in range(len(headers), width)])[:width]
        normalized = [(row + [None] * (width - len(row)))[:width] for row in rows]
        extracted.append(pd.DataFrame(normalized, columns=headers))

    if not extracted:
        raise TableScraperError(
            "No structural HTML table was found. The page may use JavaScript, "
            "the table id may be incorrect, or the page structure may have changed."
        )
    return extracted


def scrape_tables(url: str = DEFAULT_URL, table_id: Optional[str] = None) -> list[pd.DataFrame]:
    """Fetch a public page and return its structural tables as DataFrames."""
    html = fetch_html(url)
    return extract_tables(html, table_id=table_id)
