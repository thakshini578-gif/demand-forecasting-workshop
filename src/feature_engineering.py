import os
import joblib
import pandas as pd
from sklearn.preprocessing import LabelEncoder
from src.config.config import (
    DATE_COL, TARGET_COL, CATEGORICAL_COLS, FEATURE_COLS, ENCODER_DIR, TEST_FRACTION,
)


def add_features(df: pd.DataFrame) -> pd.DataFrame:
    """Step 2a: calendar features. Used by training AND by future predictions."""
    df = df.copy()
    df["day_of_week"] = df[DATE_COL].dt.day_of_week
    df["is_weekend"] = df["day_of_week"].isin([5, 6]).astype(int)
    df["month"] = df[DATE_COL].dt.month
    return df


def encoder_path(col: str) -> str:
    return os.path.join(ENCODER_DIR, f"{col}_le.pkl")


def prepare_features(df: pd.DataFrame):
    """Step 2b: encode text columns, then split by TIME (oldest rows train, newest rows test)."""
    df = df.sort_values(DATE_COL).reset_index(drop=True).copy()
    os.makedirs(ENCODER_DIR, exist_ok=True)
    for col in CATEGORICAL_COLS:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
        joblib.dump(le, encoder_path(col))

    split = int(len(df) * (1 - TEST_FRACTION))
    train, test = df.iloc[:split], df.iloc[split:]
    return train[FEATURE_COLS], test[FEATURE_COLS], train[TARGET_COL], test[TARGET_COL]
