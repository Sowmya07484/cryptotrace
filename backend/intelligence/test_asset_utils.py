import unittest

from intelligence.asset_utils import normalize_asset


class AssetTests(unittest.TestCase):
    def test_normalization(self):
        cases = [
            ("ETH", "ETH"), ("eth", "ETH"), (" ETH ", "ETH"), ("ETH-", "ETH"),
            ("DAI", "DAI"), ("USDC", "USDC"), (None, None), ("", None),
            ("\u200beth", "ETH"), ("unknown", "UNKNOWN"),
        ]
        for value, expected in cases:
            with self.subTest(value=value):
                self.assertEqual(normalize_asset(value), expected)


if __name__ == "__main__":
    unittest.main()
