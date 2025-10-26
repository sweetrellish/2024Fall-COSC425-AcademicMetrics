#!/usr/bin/env python3
"""
Simple PDF keyword search script.
Usage: python pdf_keyword_search.py /path/to/file.pdf "keyword phrase"
Returns exit code 0 and prints FOUND if keyword exists, otherwise exit code 1 and prints NOT FOUND.
"""
import sys
from pathlib import Path
# Ensure PyPDF2 is installed
try:
    import PyPDF2
except Exception:
    print("PyPDF2 is required. Install with: pip install PyPDF2")
    sys.exit(2)

# Extract text from PDF
def extract_text_from_pdf(path: Path) -> str:
    text_parts = []
    with open(path, "rb") as f:
        reader = PyPDF2.PdfReader(f)
        for page in reader.pages:
            try:
                text_parts.append(page.extract_text() or "")
            except Exception:
                # if extraction on a page fails, skip it
                continue
    return "\n".join(text_parts)

# Check if keyword exists in PDF
def keyword_in_pdf(path: Path, keyword: str) -> bool:
    keyword = keyword.strip().lower()
    if not path.exists() or not path.is_file():
        raise FileNotFoundError(f"PDF not found: {path}")
    text = extract_text_from_pdf(path)
    return keyword in text.lower()

# Main function
def main(argv):
    if len(argv) < 3:
        print("Usage: pdf_keyword_search.py /path/to/file.pdf \"keyword phrase\"")
        return 2
    pdf_path = Path(argv[1])
    keyword = argv[2]
    # Perform the search
    try:
        found = keyword_in_pdf(pdf_path, keyword)
    except FileNotFoundError as e:
        print(e)
        return 2
    except Exception as e:
        print(f"Error reading PDF: {e}")
        return 2
    # Output result
    if found:
        print("FOUND")
        return 0
    else:
        print("NOT FOUND")
        return 1

# Entry point 
if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
