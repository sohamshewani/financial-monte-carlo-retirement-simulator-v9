import numpy as np
from finance.asset import Asset
from finance.data_loader import load_data
from finance.strategy.tax_loss_harvesting import run_tax_loss_harvesting
from utils.logging import setup_logging
from utils.validation import validate_input

logger = setup_logging()

def simulate_retirement(monte_carlo_runs: int, years_to_simulate: int, initial_investment: float, risk_free_rate: float, market_volatility: float, start_age: int, retirement_age: int, asset_list: list[Asset]) -> dict:
    validate_input(monte_carlo_runs, years_to_simulate, initial_investment, risk_free_rate, market_volatility, start_age, retirement_age, asset_list)
    results = {}
    for run in range(monte_carlo_runs):
        for year in range(years_to_simulate):
            for asset in asset_list:
                asset.growth_rate = np.random.normal(risk_free_rate, market_volatility)
                asset.simulate_growth(1)
        run_tax_loss_harvesting(asset_list, years_to_simulate - (retirement_age - start_age), 5000.0)
        results[run] = {asset.name: asset.value for asset in asset_list}
    return results