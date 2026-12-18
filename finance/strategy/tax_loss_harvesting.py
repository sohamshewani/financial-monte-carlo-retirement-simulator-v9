import numpy as np
from finance.asset import Asset
from utils.validation import validate_input

def harvest_tax_loss(asset_list: list[Asset], threshold: float) -> None:
    sorted_assets = sorted(asset_list, key=lambda x: x.value, reverse=True)
    for i in range(len(sorted_assets) - 1):
        if sorted_assets[i].value - sorted_assets[i + 1].value > threshold:
            sorted_assets[i + 1].value = 0.0  # Harvest loss
            break

def run_tax_loss_harvesting(asset_list: list[Asset], years: int, threshold: float) -> None:
    validate_input(asset_list, years, threshold)
    for year in range(years):
        harvest_tax_loss(asset_list, threshold)