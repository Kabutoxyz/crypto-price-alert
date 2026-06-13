import unittest
from alerts.monitor import PriceMonitor
class TestMonitor(unittest.TestCase):
    def test_price(self):
        self.assertGreater(PriceMonitor().get_price('bitcoin'), 0)
if __name__ == '__main__': unittest.main()
