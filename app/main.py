import uuid

from fastapi import Depends, FastAPI
from app.redis_client import redis_client
from app.schema import FraudDetectionRequest, FraudDetectionResponse
from app.model import predict_fraud
import pandas as pd
from app.database import get_db, engine
from sqlalchemy.orm import Session
from app.db_models import base, User, Prediction, ModelVersion
from app.auth import router as auth_router,get_current_user
import hashlib
import json


base.metadata.create_all(bind=engine)

app = FastAPI(title="fraud detection api", description="This is a complete fraud detection machine learning Api")
app.include_router(auth_router)

@app.on_event("startup")
def startup_event():
    from app.model import load_artifact
    load_artifact()

@app.get("/")
def read_root():
    return {"message": "Welcome to the Fraud Detection API!"}

@app.post("/predict", response_model=FraudDetectionResponse)
def predict(
    request: FraudDetectionRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):

    # Convert request to dictionary
    request_data = request.dict()

    # Generate Redis cache key
    cache_key = generate_cache_key(request_data)

    # Check Redis
    cached_result = redis_client.get(cache_key)

    if cached_result:

        # Redis HIT
        result = json.loads(cached_result)

        is_fraud = result["is_fraud"]
        prediction_proba = result["confidence"]

    else:

        # Redis MISS
        input_data = pd.DataFrame([request_data])

        prediction_proba, is_fraud = predict_fraud(
            input_data
        )

        result = {
            "is_fraud": bool(is_fraud),
            "confidence": float(prediction_proba)
        }

        # Cache result for 1 hour
        redis_client.set(
            cache_key,
            json.dumps(result),
            ex=3600
        )

    # Generate request ID
    request_id = str(uuid.uuid4())

    # Get active model version
    model_version = (
        db.query(ModelVersion)
        .filter(ModelVersion.is_active == True)
        .first()
    )

    # Create prediction record
    prediction = Prediction(
        user_id=current_user.id,
        request_id=request_id,
        model_version_id=model_version.id,
        input_data=request_data,
        prediction=int(is_fraud),
        prediction_label="fraud" if is_fraud else "legitimate",
        fraud_probability=float(prediction_proba),
        threshold=float(model_version.threshold)
    )

    # Save prediction
    db.add(prediction)
    db.commit()
    db.refresh(prediction)

    # Return response
    return FraudDetectionResponse(
        prediction_id=prediction.id,
        request_id=request_id,
        is_fraud=bool(is_fraud),
        confidence=float(prediction_proba)
    )



def generate_cache_key(data: dict) -> str:

    serialized_data = json.dumps(
        data,
        sort_keys=True
    )

    data_hash = hashlib.sha256(
        serialized_data.encode()
    ).hexdigest()

    return f"fraud_prediction:{data_hash}"    