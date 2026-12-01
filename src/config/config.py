# This file stores the configuration settings for the forecasting pipeline.
"""Central place for paths and column names. To use your own dataset, change only this file."""

DATA_RAW_PATH = "data/raw/sales.csv"
DATA_CLEAN_PATH = "data/processed/clean_sales.csv"

MODEL_PATH = "models/random_forest.pkl"
ENCODER_DIR = "models"

INFERENCE_INPUT_PATH = "data/inference/future_data.csv"
INFERENCE_OUTPUT_PATH = "outputs/predictions.csv"

DATE_COL = "date"                       # the date column in your CSV
TARGET_COL = "sales_qty"                # the number you want to predict
CATEGORICAL_COLS = ["store_id", "item_id"]   # text columns that become numbers
CALENDAR_COLS = ["day_of_week", "is_weekend", "month"]   # made by add_features()

FEATURE_COLS = CATEGORICAL_COLS + CALENDAR_COLS
TEST_FRACTION = 0.2                     # the LAST 20% of dates is the test set
