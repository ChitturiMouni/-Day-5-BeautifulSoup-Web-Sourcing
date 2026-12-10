# Project Documentation: BeautifulSoup Web Sourcing

## 1. Project description

This project uses Python and BeautifulSoup to collect structured tabular information from public web pages. It downloads HTML, identifies table elements, extracts column headings and row values, converts the information into Pandas DataFrames, and saves the extracted data as CSV files.

## 2. Objective

- Understand the basic structure of an HTML page.
- Locate structural HTML tables using BeautifulSoup.
- Extract table headers and row data.
- Organize extracted information with Pandas.
- Save the results in CSV format for further analysis.

## 3. Technologies used

- Python – main programming language.
- Requests – downloads webpage HTML.
- BeautifulSoup – parses HTML and locates table elements.
- Pandas – organizes extracted rows into DataFrames.
- lxml – available as an additional HTML parsing dependency.

## 4. Workflow

1. Provide a public webpage URL.
2. Send an HTTP GET request to retrieve the HTML.
3. Parse the HTML using BeautifulSoup.
4. Find all `<table>` elements or a selected table by its id.
5. Extract column headings and cell values from each row.
6. Convert the extracted rows into a Pandas DataFrame.
7. Export the table to a CSV file.
8. Verify extraction logic using a local sample HTML test.

## 5. Output

The scraper prints the number of rows and columns, displays a preview of the extracted table, and saves the complete table in the `data/` folder.

## 6. Limitations and responsible use

The project works with tables present in the downloaded HTML. It does not execute JavaScript. Some websites load data dynamically, require authentication, or restrict automated access. Always follow the website's terms, robots.txt guidance, and rate limits. Do not collect private or sensitive information.

## 7. Conclusion

The project demonstrates a basic and reusable web-sourcing workflow. BeautifulSoup identifies the HTML table structure, while Pandas makes the extracted information easier to inspect, analyze, and store.
