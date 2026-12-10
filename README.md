# Day 5 – BeautifulSoup Web Sourcing

A beginner-friendly Python project that retrieves a public HTML page, uses BeautifulSoup to locate structural `<table>` elements, converts table rows into Pandas DataFrames, and exports the results to CSV.

## Example source

The default demonstration page is Scrape This Site's public hockey teams table:

`https://www.scrapethissite.com/pages/forms/`

Use the website respectfully. Check its terms and robots.txt, keep requests limited, and do not scrape login-protected, private, or personal information. Websites can change their HTML structure or block automated requests.

## Features

- Downloads public HTML with Requests.
- Parses HTML using BeautifulSoup.
- Finds all structural `<table>` elements, or one table by its HTML `id`.
- Extracts table headers and rows.
- Handles uneven row lengths.
- Converts results into Pandas DataFrames.
- Exports extracted tables to CSV.
- Includes an offline verification test.

## Project structure

```text
Day5_BeautifulSoup_Web_Sourcing/
├── data/
├── reports/
├── src/
│   ├── __init__.py
│   └── scraper.py
├── .gitignore
├── main.py
├── requirements.txt
├── verify_project.py
└── README.md
```

## Setup on Windows PowerShell

Open PowerShell in this project folder:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run the scraper

Use the default public practice page:

```powershell
python main.py
```

Choose another public page:

```powershell
python main.py --url "https://example.com/page-with-a-table"
```

Save output to a different location:

```powershell
python main.py --output "data/my_table.csv"
```

If you know the table's HTML id:

```powershell
python main.py --table-id "table"
```

The scraper exports each extracted table to a CSV file and prints a five-row preview.

## Verify the project

Run the offline test:

```powershell
python verify_project.py
```

Expected output:

```text
PASS: HTML table extraction test
PASS: Headers, rows, and cell values verified
All offline checks passed.
```

This test uses sample HTML and does not require an internet connection.

## Notes and troubleshooting

- `No structural HTML table was found`: the page may build its table with JavaScript or may not contain a `<table>` element. This project targets server-rendered HTML tables.
- `Could not retrieve`: check your internet connection, URL, and whether the website permits automated access.
- `403` or `429`: the site may block or rate-limit requests. Do not try to bypass access controls; use an official API or an approved dataset instead.
- Keep `.venv/` out of GitHub. It is already listed in `.gitignore`.

## Learning outcome

This project demonstrates how to request a public webpage, parse its HTML structure, extract table headings and cell values, organize the result with Pandas, and save structured data for later analysis.
