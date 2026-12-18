import numpy as np
import pandas as pd
from finance.asset import Asset

def validate_input(*args, **kwargs):
    for arg in args:
        if not isinstance(arg, (int, float, list, dict, Asset, pd.DataFrame)):
            raise TypeError(f'Invalid argument type: {type(arg)}')
    for key, value in kwargs.items():
        if not isinstance(value, (int, float, list, dict, Asset, pd.DataFrame)):
            raise TypeError(f'Invalid argument type for key {key}: {type(value)}')