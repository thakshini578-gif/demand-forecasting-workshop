import os
import joblib
import pandas as pd
from src.feature_engineering import add_features, encoder_path
from src.config.config import (
    DATE_COL, TARGET_COL, CATEGORICAL_COLS, FEATURE_COLS, INFERENCE_OUTPUT_PATH,
)


def run_inference_future_predict(model_path: str, input_path: str, output_path: str = INFERENCE_OUTPUT_PATH):
    """Step 5: predict a future file using the SAME features and encoders as training."""
    df = pd.read_csv(input_path)
    df[DATE_COL] = pd.to_datetime(df[DATE_COL])
    df = df.dropna()
    df = add_features(df)

    for col in CATEGORICAL_COLS:
        path = encoder_path(col)
        if not os.path.exists(path):
            raise FileNotFoundError(f"Encoder {path} not found. Train first.")
        df[col] = joblib.load(path).transform(df[col])

    if not os.path.exists(model_path):
        raise FileNotFoundError(f"Model not found at {model_path}")
    model = joblib.load(model_path)

    df[f"{TARGET_COL}_pred"] = model.predict(df[FEATURE_COLS])

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    df.to_csv(output_path, index=False)
    return df
