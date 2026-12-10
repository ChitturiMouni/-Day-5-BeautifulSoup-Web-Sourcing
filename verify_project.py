"""Offline checks for the scraper's extraction logic."""

from src.scraper import extract_tables


SAMPLE_HTML = """
<html><body>
<table id="sample">
  <tr><th>Country</th><th>Capital</th></tr>
  <tr><td>India</td><td>New Delhi</td></tr>
  <tr><td>Japan</td><td>Tokyo</td></tr>
</table>
</body></html>
"""


def main():
    tables = extract_tables(SAMPLE_HTML, table_id="sample")
    assert len(tables) == 1, "Expected exactly one table"
    df = tables[0]
    assert list(df.columns) == ["Country", "Capital"], "Headers do not match"
    assert len(df) == 2, "Expected two data rows"
    assert df.iloc[0]["Country"] == "India", "First data row is incorrect"
    assert df.iloc[1]["Capital"] == "Tokyo", "Second data row is incorrect"
    print("PASS: HTML table extraction test")
    print("PASS: Headers, rows, and cell values verified")
    print("All offline checks passed.")


if __name__ == "__main__":
    main()
