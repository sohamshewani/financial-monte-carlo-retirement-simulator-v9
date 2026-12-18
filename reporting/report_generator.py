import pandas as pd
from finance.asset import Asset
from finance.strategy.monte_carlo import simulate_retirement
from utils.validation import validate_input
from utils.logging import setup_logging

logger = setup_logging()

def generate_report(run_results: dict) -> pd.DataFrame:
    df = pd.DataFrame(run_results)
    df = df.T
    df.index = df.index.astype(int)
    return df