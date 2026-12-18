import os
import sys
from dataclasses import dataclass

@dataclass
class Config:
    monte_carlo_runs: int = 10000
    years_to_simulate: int = 30
    start_age: int = 30
    retirement_age: int = 65
    initial_investment: float = 100000.0
    risk_free_rate: float = 0.02
    market_volatility: float = 0.15
    tax_bracket: float = 0.25
    tax_loss_harvest_threshold: float = 5000.0
    logging_level: str = 'INFO'

# Load configuration from environment variables
config = Config(
    monte_carlo_runs=os.getenv('MONTE_CARLO_RUNS', config.monte_carlo_runs),
    years_to_simulate=os.getenv('YEARS_TO_SIMULATE', config.years_to_simulate),
    start_age=os.getenv('START_AGE', config.start_age),
    retirement_age=os.getenv('RETIREMENT_AGE', config.retirement_age),
    initial_investment=os.getenv('INITIAL_INVESTMENT', config.initial_investment),
    risk_free_rate=os.getenv('RISK_FREE_RATE', config.risk_free_rate),
    market_volatility=os.getenv('MARKET_VOLATILITY', config.market_volatility),
    tax_bracket=os.getenv('TAX_BRACKET', config.tax_bracket),
    tax_loss_harvest_threshold=os.getenv('TAX_LOSS_HARVEST_THRESHOLD', config.tax_loss_harvest_threshold),
    logging_level=os.getenv('LOGGING_LEVEL', config.logging_level)
)