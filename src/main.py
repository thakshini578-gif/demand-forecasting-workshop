from src.data_preprocessing import preprocess_run
from src.feature_engineering import add_features, prepare_features
from src.train_model import train_model
from src.evaluate_model import evaluate_model
from src.run_inference_future_predict import run_inference_future_predict
from src.config.config import MODEL_PATH, INFERENCE_INPUT_PATH, INFERENCE_OUTPUT_PATH
from src.utils.logger import get_logger

logger = get_logger("DemandForecastPipeline")


def main():
    logger.info("Starting Demand Forecasting Pipeline")

    df = preprocess_run()                                   # Step 1
    logger.info("Data preprocessing completed")

    df = add_features(df)                                   # Step 2
    X_train, X_test, y_train, y_test = prepare_features(df)
    logger.info("Features prepared and time-based split done")

    model = train_model(X_train, y_train, model_path=MODEL_PATH)   # Step 3
    logger.info(f"Model training and saving completed at {MODEL_PATH}")

    evaluate_model(model, X_test, y_test)                   # Step 4
    logger.info("Model evaluation completed")

    run_inference_future_predict(MODEL_PATH, INFERENCE_INPUT_PATH, INFERENCE_OUTPUT_PATH)   # Step 5
    logger.info("Inference completed and predictions saved")
    logger.info("Pipeline completed successfully")


if __name__ == "__main__":
    main()
