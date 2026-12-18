import pandas as pd
from finance.data_loader import load_data
from utils.validation import validate_input

def load_csv(file_path: str) -> pd.DataFrame:
    try:
        return pd.read_csv(file_path)
    except FileNotFoundError as e:
        raise FileNotFoundError(f'File not found: {file_path}') from e
    except pd.errors.EmptyDataError as e:
        raise pd.errors.EmptyDataError('No data in the file') from e
    except Exception as e:
        raise Exception(f'Failed to load CSV: {e}')

def save_csv(df: pd.DataFrame, file_path: str) -> None:
    try:
        df.to_csv(file_path, index=False)
    except Exception as e:
        raise Exception(f'Failed to save CSV: {e}')

def load_and_validate(file_path: str) -> pd.DataFrame:
    df = load_csv(file_path)
    validate_input(df)
    return df