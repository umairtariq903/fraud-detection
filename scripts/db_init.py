from app.database import SessionLocal, engine, base
from app.db_models import ModelVersion

# Create database tables if they don't exist
base.metadata.create_all(bind=engine)

db = SessionLocal()

try:
    existing = db.query(ModelVersion).filter(
        ModelVersion.version == "1.0.0"
    ).first()

    if not existing:
        model_version = ModelVersion(
            version="1.0.0",
            algorithm="XGBoost",
            model_path="models/fraud_detection_xgb_model.pkl",
            metrics={
                "precision": 0.9697,
                "recall": 0.8421,
                "f1": 0.9014,
                "roc_auc": 0.9741
            },
            threshold=0.40,
            is_active=True
        )

        db.add(model_version)
        db.commit()

        print("Model version registered successfully.")
    else:
        print("Model version already exists. Skipping.")

finally:
    db.close()