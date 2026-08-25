from pathlib import Path
import joblib

def load_artifact():
    global model,feature_names,threshold
    BASE_DIR = Path(__file__).resolve().parent.parent
    model_path = BASE_DIR / "models" / "fraud_detection_xgb_model.pkl"
    threshold_path = BASE_DIR / "models" / "fraud_detection_threshold.pkl"
    model = joblib.load(model_path)
    feature_names = joblib.load(BASE_DIR / "models" / "fraud_detection_feature_names.pkl")
    threshold = joblib.load(threshold_path)

def predict_fraud(input_data):
    # Ensure the input data has the correct feature order
    input_data = input_data[feature_names]

    # Make prediction
    prediction_proba = model.predict_proba(input_data)[:, 1][0]
    is_fraud = prediction_proba >= threshold

    return is_fraud, prediction_proba
