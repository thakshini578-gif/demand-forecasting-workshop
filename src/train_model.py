import os
import joblib
from sklearn.ensemble import RandomForestRegressor
from src.config.config import MODEL_PATH


def train_model(X_train, y_train, model_path=None):
    """Step 3: fit a random forest and save it."""
    model_path = model_path or MODEL_PATH
    model = RandomForestRegressor(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    os.makedirs(os.path.dirname(model_path), exist_ok=True)
    joblib.dump(model, model_path)
    print(f"Model saved to {model_path}")
    return model
