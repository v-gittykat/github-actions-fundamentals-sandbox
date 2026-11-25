import unittest

from shop import subtotal_cents


class SubtotalTests(unittest.TestCase):
    def test_multiple_items(self):
        self.assertEqual(subtotal_cents(3, 250), 750)

    def test_zero_quantity(self):
        self.assertEqual(subtotal_cents(0, 250), 0)

    def test_zero_price(self):
        self.assertEqual(subtotal_cents(3, 0), 0)

    def test_negative_quantity_is_rejected(self):
        with self.assertRaises(ValueError):
            subtotal_cents(-1, 250)

    def test_negative_price_is_rejected(self):
        with self.assertRaises(ValueError):
            subtotal_cents(3, -1)


if __name__ == "__main__":
    unittest.main()
