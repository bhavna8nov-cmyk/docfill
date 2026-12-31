# docfill: fill spreadsheet gaps from PDF documents

Looking up certificate numbers by opening PDFs one at a time is slow and error-prone. This tool finds the right document for each item, extracts the value and writes it into the spreadsheet, noting where it came from.

This is an independent demo. All data, names and number formats are made up.

## How it works
1. Look for the newest matching PDF in the item's order folder.
2. If none, search the archive by purchase reference.
3. If still none, try items processed in the same group.
4. Never overwrite an existing value, and record the source file.

## Run it
    pip install -r requirements.txt
    python make_sample_data.py
    python -m docfill
    python -m unittest discover -s tests -t .

Add a new document type in `rules.json`, with no code changes. Use `--ocr` for scanned PDFs (needs Tesseract, Poppler, `pytesseract` and `pdf2image`).

**Tech:** Python, pandas, pdfplumber, regular expressions, unittest

---
Created by **Bhavna Bhavna** · [GitHub](https://github.com/bhavna8nov-cmyk) · [LinkedIn](https://www.linkedin.com/in/bhavna-bhavna-6409b9358)
