"""Command-line runner for the BeautifulSoup Web Sourcing project."""

import argparse
from pathlib import Path

from src.scraper import DEFAULT_URL, TableScraperError, scrape_tables


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Extract structural HTML tables from a public web page."
    )
    parser.add_argument("--url", default=DEFAULT_URL, help="Public HTML page URL")
    parser.add_argument("--table-id", default=None, help="Optional HTML table id")
    parser.add_argument("--output", default="data/extracted_table.csv", help="CSV output path")
    args = parser.parse_args()

    try:
        tables = scrape_tables(args.url, table_id=args.table_id)
        output = Path(args.output)
        output.parent.mkdir(parents=True, exist_ok=True)

        for index, table in enumerate(tables, start=1):
            target = output if len(tables) == 1 else output.with_name(
                f"{output.stem}_{index}{output.suffix}"
            )
            table.to_csv(target, index=False, encoding="utf-8-sig")
            print(f"\nTable {index}: {len(table)} rows x {len(table.columns)} columns")
            print(table.head(5).to_string(index=False))
            print(f"Saved: {target.resolve()}")

    except (TableScraperError, ValueError) as exc:
        print(f"ERROR: {exc}")
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
