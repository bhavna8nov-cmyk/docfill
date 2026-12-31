# Author: Bhavna Bhavna (github.com/bhavna8nov-cmyk)
"""Command line: python -m docfill --help"""
import argparse
import json
import logging
from pathlib import Path

import pandas as pd

from .pipeline import fill


def main() -> None:
    parser = argparse.ArgumentParser(prog="docfill", description=__doc__)
    parser.add_argument("--data", type=Path, default=Path("sample_data"))
    parser.add_argument("--rules", type=Path, default=Path("rules.json"))
    parser.add_argument("--ocr", action="store_true", help="read scanned PDFs")
    args = parser.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(levelname)s %(message)s")

    table = pd.read_excel(args.data / "items.xlsx", dtype=str)
    rules = json.loads(args.rules.read_text())
    result = fill(table, rules, args.data / "orders", args.data / "archive", args.ocr)
    output = args.data / "items_filled.xlsx"
    result.to_excel(output, index=False)
    print(result.to_string(index=False))
    print(f"Saved {output}")


if __name__ == "__main__":
    main()
