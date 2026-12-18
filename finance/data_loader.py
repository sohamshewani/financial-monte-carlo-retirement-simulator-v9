import pandas as pd
from utils.validation import validate_input

def load_data(file_path: str) -> pd.DataFrame:
    df = pd.read_csv(file_path)
    validate_input(df)
    return df