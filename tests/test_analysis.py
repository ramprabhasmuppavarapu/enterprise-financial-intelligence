import unittest
from analysis import generate, summarize

class FinancialTests(unittest.TestCase):
    def test_unique_grain(self):
        rows = generate()
        self.assertEqual(len(rows), 48)
        self.assertEqual(len({r[:2] for r in rows}), 48)

    def test_reconciliation(self):
        rows = generate()
        report = summarize(rows)
        self.assertEqual(len(report), 4)
        self.assertEqual(sum(r[3] for r in report), sum(r[4]-r[5]-r[2]+r[3] for r in rows))
        for r in report:
            self.assertEqual(r[3], r[2]-r[1])

    def test_nonnegative_inputs(self):
        self.assertTrue(all(min(r[2:]) >= 0 for r in generate()))
