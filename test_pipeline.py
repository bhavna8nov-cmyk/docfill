# Author: Bhavna Bhavna (github.com/bhavna8nov-cmyk)
import json
import tempfile
import unittest
from pathlib import Path

import pandas as pd

from docfill.pipeline import fill
from make_sample_data import create


class FillTest(unittest.TestCase):
    def test_fill(self):
        with tempfile.TemporaryDirectory() as folder:
            data = create(Path(folder))
            rules = json.loads(Path("rules.json").read_text())
            table = pd.read_excel(data / "items.xlsx", dtype=str)
            result = fill(table, rules, data / "orders", data / "archive").set_index("item_id")
        self.assertEqual(result.at["A1", "test_report"], "TR-1001")  # own folder
        self.assertEqual(result.at["A2", "test_report"], "TR-1002")  # archive
        self.assertEqual(result.at["A2", "heat_certificate"], "HC-5001")  # same group
        self.assertEqual(result.at["A3", "test_report"], "TR-0999")  # not overwritten
        self.assertEqual(result.at["A3", "heat_certificate"], "")  # nothing to find
