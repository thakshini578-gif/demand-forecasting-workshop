import pandas as pd
from src.config.config import DATA_RAW_PATH, DATE_COL


def preprocess_run() -> pd.DataFrame:
    """Step 1: read the raw file, parse dates, drop empty rows, sort by date."""
    df = pd.read_csv(DATA_RAW_PATH)
    df[DATE_COL] = pd.to_datetime(df[DATE_COL])
    df = df.dropna().sort_values(DATE_COL).reset_index(drop=True)
    return df
