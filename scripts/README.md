PDF keyword search helper

This small script lets you search a PDF for a keyword from a website or CLI.

Requirements:
- PyPDF2

Install:

pip install PyPDF2

Usage:

python pdf_keyword_search.py /absolute/path/to/file.pdf "keyword to search"

Exit codes:
- 0: keyword found (prints FOUND)
- 1: keyword not found (prints NOT FOUND)
- 2: error (file not found or extraction error)
