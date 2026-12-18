import unittest
from finance.strategy.monte_carlo import simulate_retirement
from finance.asset import Asset
from finance.data_loader import load_data
from utils.validation import validate_input
from utils.logging import setup_logging

logger = setup_logging()

class TestMonteCarlo(unittest.TestCase):
    def setUp(self):
        self.asset = Asset('Test Asset', 100000.0)
        self.run_results = simulate_retirement(10, 10, 100000.0, 0.02, 0.15, 30, 65, [self.asset])

    def test_simulate_retirement(self):
        self.assertIsInstance(self.run_results, dict)
        self.assertIn(0, self.run_results)
        self.assertGreater(len(self.run_results[0]), 0)

if __name__ == '__main__':
    unittest.main()