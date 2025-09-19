#!/usr/bin/env python3
"""
read_html_table.py

Author:Randolph Scott
Date: 2025-09-19

Description:
This script downloads or reads an HTML page, finds all tables, and saves 
each table as a CSV file.

Usage:
    python3 read_html_table.py 

Example:
    python3 read_html_table.py 
https://en.wikipedia.org/wiki/Comparison_of_programming_languages
"""

# =============================================
# Author: Josh Scott
# Date: 2025-09-19
# Course: cost 332
# I affirm this is my original work and follows
# all academic integrity policies.
# =============================================
import sys
import urllib.request
import os
import csv
from html.parser import HTMLParser

class TableParser(HTMLParser):
    """
    A basic HTML parser that extracts tables into lists of rows.
    """
    def __init__(self):
        super().__init__()
        self.in_table = False
        self.in_row = False
        self.in_cell = False
        self.tables = []
        self.current_table = []
        self.current_row = []
        self.current_cell = ''

    def handle_starttag(self, tag, attrs):
        if tag == 'table':
            self.in_table = True
            self.current_table = []
        elif tag == 'tr' and self.in_table:
            self.in_row = True
            self.current_row = []
        elif tag in ('td', 'th') and self.in_row:
            self.in_cell = True
            self.current_cell = ''

    def handle_endtag(self, tag):
        if tag == 'table' and self.in_table:
            self.in_table = False
            self.tables.append(self.current_table)
        elif tag == 'tr' and self.in_row:
            self.in_row = False
            self.current_table.append(self.current_row)
        elif tag in ('td', 'th') and self.in_cell:
            self.in_cell = False
            cleaned = self.current_cell.strip().replace('\n', ' ')
            self.current_row.append(cleaned)

    def handle_data(self, data):
        if self.in_cell:
            self.current_cell += data

def fetch_html(source):
    """
    Fetch HTML from a URL or local file.
    Adds User Agent header to avoid 403 errors.
    """
    if source.startswith("http://") or source.startswith("https://"):
        # Pretend to be a web browser so Wikipedia doesn't block us
        headers = {'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7)'}
        request = urllib.request.Request(source, headers=headers)
        with urllib.request.urlopen(request) as response:
            return response.read().decode('utf-8')
    else:
        # It's a local file
        with open(source, 'r', encoding='utf-8') as f:
            return f.read()


def write_tables_to_csv(tables, prefix="table"):
    """
    Save each table to a CSV file named table_1.csv, table_2.csv, etc.
    """
    for i, table in enumerate(tables):
        filename = f"{prefix}_{i+1}.csv"
        with open(filename, 'w', newline='', encoding='utf-8') as f:
            writer = csv.writer(f)
            for row in table:
                writer.writerow(row)
        print(f" Saved: {filename}")

def main():
    if len(sys.argv) != 2:
        print(" Usage: python3 read_html_table.py <URL or HTML filename>")
        return

    source = sys.argv[1]
    html = fetch_html(source)

    parser = TableParser()
    parser.feed(html)

    if not parser.tables:
        print("️ No tables found on the page.")
    else:
        print(f" Found {len(parser.tables)} table(s). Saving to CSV...")
        write_tables_to_csv(parser.tables)

if __name__ == '__main__':
    main()

