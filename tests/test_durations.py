"""Regression tests for the duration parser actually selected by the notebook."""

import ast
import json
from pathlib import Path
import unittest


def notebook_parser():
    notebook = json.loads(Path("audible-cleaning.ipynb").read_text(encoding="utf-8"))
    source = "".join(notebook["cells"][27]["source"])
    definitions = [
        node for node in ast.parse(source).body
        if isinstance(node, (ast.FunctionDef, ast.ImportFrom))
    ]
    namespace = {}
    exec(compile(ast.Module(body=definitions, type_ignores=[]), "duration-cell", "exec"), namespace)
    return namespace["convert_time_to_minutes"]


class DurationTests(unittest.TestCase):
    def test_dml01_singular_minute_is_not_lost(self):
        self.assertEqual(notebook_parser()("6 hrs and 1 min"), 361)

    def test_dml01_minutes_only_is_not_zero(self):
        self.assertEqual(notebook_parser()("45 mins"), 45)

    def test_singular_and_plural_hours_and_minutes(self):
        parser = notebook_parser()
        for raw, expected in [("1 hr and 1 min", 61), ("2 hrs", 120),
                              ("1 hr", 60), ("0 mins", 0), (" 2 HRS and 5 MINS ", 125),
                              ("1 hour and 2 minutes", 62), ("2 hours 1 minute", 121)]:
            with self.subTest(raw=raw):
                self.assertEqual(parser(raw), expected)

    def test_missing_duration_is_unknown(self):
        parser = notebook_parser()
        for raw in (None, float("nan"), "", "  "):
            with self.subTest(raw=raw):
                self.assertIsNone(parser(raw))

    def test_unrecognized_duration_is_rejected_not_zero(self):
        parser = notebook_parser()
        for raw in ("abridged", "1 hr garbage", "-1 hr", "1.5 hrs", "1 hr and", 45):
            with self.subTest(raw=raw):
                with self.assertRaisesRegex(ValueError, "duration"):
                    parser(raw)
