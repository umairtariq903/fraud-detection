from pydantic import BaseModel, Field

class FraudDetectionRequest(BaseModel):
    Time: float = Field(..., description="Timestamp of the transaction")
    Amount: float = Field(..., description="Amount of the transaction")
    V1: float = Field(..., description="Feature V1 of the transaction")
    V2: float = Field(..., description="Feature V2 of the transaction")
    V3: float = Field(..., description="Feature V3 of the transaction")
    V4: float = Field(..., description="Feature V4 of the transaction")
    V5: float = Field(..., description="Feature V5 of the transaction")
    V6: float = Field(..., description="Feature V6 of the transaction")
    V7: float = Field(..., description="Feature V7 of the transaction")
    V8: float = Field(..., description="Feature V8 of the transaction")
    V9: float = Field(..., description="Feature V9 of the transaction")
    V10: float = Field(..., description="Feature V10 of the transaction")
    V11: float = Field(..., description="Feature V11 of the transaction")
    V12: float = Field(..., description="Feature V12 of the transaction")
    V13: float = Field(..., description="Feature V13 of the transaction")
    V14: float = Field(..., description="Feature V14 of the transaction")
    V15: float = Field(..., description="Feature V15 of the transaction")
    V16: float = Field(..., description="Feature V16 of the transaction")
    V17: float = Field(..., description="Feature V17 of the transaction")
    V18: float = Field(..., description="Feature V18 of the transaction")
    V19: float = Field(..., description="Feature V19 of the transaction")
    V20: float = Field(..., description="Feature V20 of the transaction")
    V21: float = Field(..., description="Feature V21 of the transaction")
    V22: float = Field(..., description="Feature V22 of the transaction")
    V23: float = Field(..., description="Feature V23 of the transaction")
    V24: float = Field(..., description="Feature V24 of the transaction")
    V25: float = Field(..., description="Feature V25 of the transaction")
    V26: float = Field(..., description="Feature V26 of the transaction")
    V27: float = Field(..., description="Feature V27 of the transaction")
    V28: float = Field(..., description="Feature V28 of the transaction")

class FraudDetectionResponse(BaseModel):
    prediction_id: int
    request_id: str
    is_fraud: bool
    confidence: float

class UserCreate(BaseModel):
    username: str = Field(..., description="Username of the user")
    email: str = Field(..., description="Email address of the user")
    password: str = Field(..., description="Password of the user")

class UserLogin(BaseModel):
    username: str = Field(..., description="Username of the user")
    password: str = Field(..., description="Password of the user")        