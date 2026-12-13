import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from cleaner import clean_rows, normalize_date, normalize_phone, normalize_text


class TestNormalize(unittest.TestCase):
    def test_text_trims_and_converts_digits(self):
        self.assertEqual(normalize_text("  أحمد   ١٢٣ "), "أحمد 123")

    def test_phone_local_yemeni(self):
        self.assertEqual(normalize_phone("771234567"), "+967771234567")
        self.assertEqual(normalize_phone("00967 770 111 222"), "+967770111222")
        self.assertEqual(normalize_phone("+967 733 456 789"), "+967733456789")

    def test_phone_rejects_text(self):
        self.assertIsNone(normalize_phone("not a phone"))

    def test_dates_unify_to_iso(self):
        self.assertEqual(normalize_date("12/03/2026"), "2026-03-12")
        self.assertEqual(normalize_date("01.04.2026"), "2026-04-01")
        self.assertIsNone(normalize_date("next week"))


class TestCleanRows(unittest.TestCase):
    def test_dedupe_empty_and_normalize(self):
        rows = [
            ["الاسم", "رقم الهاتف", "تاريخ التسجيل"],
            [" أحمد محمد ", "771234567", "12/03/2026"],
            ["أحمد محمد", "+967771234567", "2026-03-12"],   # duplicate after cleaning
            ["", "", ""],                                     # empty
            ["سارة علي", "733456789", "2026-03-15"],
        ]
        cleaned, stats = clean_rows(rows)
        self.assertEqual(stats["rows_in"], 4)
        self.assertEqual(stats["rows_out"], 2)
        self.assertEqual(stats["duplicates_removed"], 1)
        self.assertEqual(stats["empty_removed"], 1)
        self.assertEqual(cleaned[1], ["أحمد محمد", "+967771234567", "2026-03-12"])


if __name__ == "__main__":
    unittest.main()
