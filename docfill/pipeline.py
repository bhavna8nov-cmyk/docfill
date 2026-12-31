# Author: Bhavna Bhavna (github.com/bhavna8nov-cmyk)
"""Find the right document for each row and fill in the missing values."""
import logging
from pathlib import Path

import pandas as pd

from .extract import extract, read_text

log = logging.getLogger(__name__)


def latest_pdf(folder: Path, *keywords: str) -> Path | None:
    """Newest PDF under folder whose filename contains every keyword."""
    if not folder.is_dir():
        return None
    matches = [
        p for p in folder.rglob("*.pdf")
        if all(k.lower() in p.name.lower() for k in keywords)
    ]
    return max(matches, key=lambda p: p.stat().st_mtime, default=None)


def find_value(row, rule: dict, orders: Path, archive: Path, ocr: bool):
    """Search the order's own folder first, then the archive by purchase ref."""
    document = latest_pdf(orders / row["order_id"], rule["keyword"])
    if document is None and row["purchase_ref"]:
        document = latest_pdf(archive, rule["keyword"], row["purchase_ref"])
    if document is None:
        return None, None
    try:
        return extract(read_text(document, ocr), rule["pattern"]), document
    except Exception:
        log.exception("Could not read %s", document)
        return None, document


def fill(table: pd.DataFrame, rules: list[dict], orders: Path, archive: Path,
         ocr: bool = False) -> pd.DataFrame:
    """Fill empty cells and record where each new value came from.

    Existing values are never overwritten. If an item has no document, items in
    the same group_id (processed together) are tried next.
    """
    result = table.fillna("").astype(str)
    for rule in rules:
        field, source = rule["field"], f"{rule['field']}_source"
        result[source] = ""
        for index, row in result.iterrows():
            if row[field]:
                continue
            peers = result[(result["group_id"] == row["group_id"])
                           & (result.index != index)] if row["group_id"] else result.iloc[0:0]
            for candidate in [row, *(peer for _, peer in peers.iterrows())]:
                value, document = find_value(candidate, rule, orders, archive, ocr)
                if value:
                    result.at[index, field] = value
                    result.at[index, source] = f"{document.name} (item {candidate['item_id']})"
                    break
            else:
                log.warning("%s: no %s found", row["item_id"], field)
    return result
