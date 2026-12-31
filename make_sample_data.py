# Author: Bhavna Bhavna (github.com/bhavna8nov-cmyk)
"""Create made-up spreadsheets and PDFs so anyone can run the project."""
from pathlib import Path

import pandas as pd
from reportlab.pdfgen.canvas import Canvas


def make_pdf(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    page = Canvas(str(path))
    page.drawString(72, 720, text)
    page.save()


def create(root: Path = Path("sample_data")) -> Path:
    make_pdf(root / "orders/ORD-001/test_result.pdf", "Report No: TR-1001")
    make_pdf(root / "orders/ORD-001/heat_record.pdf", "Certificate No: HC-5001")
    make_pdf(root / "archive/REF-22_test.pdf", "Report No: TR-1002")
    pd.DataFrame(
        [["A1", "ORD-001", "REF-11", "G1", "", ""],
         ["A2", "ORD-002", "REF-22", "G1", "", ""],
         ["A3", "ORD-003", "", "", "TR-0999", ""]],
        columns=["item_id", "order_id", "purchase_ref", "group_id",
                 "test_report", "heat_certificate"],
    ).to_excel(root / "items.xlsx", index=False)
    return root


if __name__ == "__main__":
    print("Created", create())
