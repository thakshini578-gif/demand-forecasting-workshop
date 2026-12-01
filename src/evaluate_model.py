from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from src.utils.metrics import calculate_mape


def evaluate_model(model, X_test, y_test):
    """Step 4: score the model on the held-out (newest) rows."""
    y_pred = model.predict(X_test)
    scores = {
        "MAE": mean_absolute_error(y_test, y_pred),
        "MSE": mean_squared_error(y_test, y_pred),
        "R2": r2_score(y_test, y_pred),
        "MAPE %": calculate_mape(y_test, y_pred),
    }
    for k, v in scores.items():
        print(f"{k}: {v:.4f}")
    return scores
