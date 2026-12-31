# Author: Bhavna Bhavna (github.com/bhavna8nov-cmyk)
"""Read text from PDFs and pull out one field with a regular expression."""
import logging
import re
from pathlib import Path

import pdfplumber

log = logging.getLogger(__name__)


def read_text(pdf: Path, ocr: bool = False) -> str:
    """Return the PDF's text layer. If it is empty and ocr=True, use Tesseract."""
    with pdfplumber.open(pdf) as doc:
        text = "\n".join(page.extract_text() or "" for page in doc.pages)
    if text.strip() or not ocr:
        return text
    import pytesseract  # optional dependencies
    from pdf2image import convert_from_path

    return "\n".join(pytesseract.image_to_string(image)
                     for image in convert_from_path(pdf, dpi=300))


def extract(text: str, pattern: str) -> str | None:
    """Return the first capture group of pattern, or None."""
    match = re.search(pattern, text, flags=re.IGNORECASE)
    return match.group(1).strip() if match else None
