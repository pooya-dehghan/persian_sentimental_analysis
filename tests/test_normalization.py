"""Regression tests for the existing Persian normalizer."""

import unittest

from persian_sentiment.preprocessing.normalization import normalize_persian
from persian_sentiment.tokenizer import normalize_persian as legacy_normalize


class TestNormalization(unittest.TestCase):
    def test_existing_behavior(self):
        cases = [
            ("علي كيك 123", "علی کیک ۱۲۳"),
            ("١٢٣", "۱۲۳"),
            ("  غذا   خوب\nبود  ", "غذا خوب بود"),
            ("م\u200c\u200cیروم", "م\u200cیروم"),
            ("\u200cغذا\u200c", "غذا"),
            ("غذا خيلي خووووب بود!!! 😍", "غذا خیلی خووووب بود!!! 😍"),
            ("خوب نبود", "خوب نبود"),
            ("", ""),
        ]
        for raw, expected in cases:
            with self.subTest(raw=raw):
                self.assertEqual(normalize_persian(raw), expected)

    def test_idempotence(self):
        raw = "  كيك ۱۲۳  مي\u200c\u200cخواهم! "
        normalized = normalize_persian(raw)
        self.assertEqual(normalize_persian(normalized), normalized)

    def test_legacy_import(self):
        self.assertIs(legacy_normalize, normalize_persian)


if __name__ == "__main__":
    unittest.main()
