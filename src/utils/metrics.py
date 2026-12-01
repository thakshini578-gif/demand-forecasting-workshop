import numpy as np


def calculate_mape(y_true, y_pred):
    """Mean absolute percentage error, in %. Rows where the truth is 0 are skipped."""
    y_true, y_pred = np.array(y_true, dtype=float), np.array(y_pred, dtype=float)
    keep = y_true != 0
    return float(np.mean(np.abs((y_true[keep] - y_pred[keep]) / y_true[keep])) * 100)
