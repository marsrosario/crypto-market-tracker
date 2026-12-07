from app import parse_coin
import unittest
class TestApp(unittest.TestCase):
    def test_price(self):
        self.assertEqual(parse_coin("bitcoin",{"priceUsd":"5.25","symbol":"BTC"})["price"],5.25)
    def test_invalid(self):
        with self.assertRaises(ValueError):
            parse_coin("bitcoin",{"priceUsd":"NaN","symbol":"BTC"})
