from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib
import numpy as np
import pandas as pd
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Fraud Detection API")

# Enable CORS for frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load model and scaler
try:
    model = joblib.load('models/fraud_model.joblib')
    scaler = joblib.load('models/scaler.joblib')
except:
    print("Model or Scaler not found. Please train the model first.")
    model = None
    scaler = None

class Transaction(BaseModel):
    v_features: list[float]  # V1 to V28
    amount: float

@app.get("/")
async def root():
    return {"message": "Fraud Detection API is running"}

@app.post("/predict")
async def predict(transaction: Transaction):
    if model is None or scaler is None:
        raise HTTPException(status_code=500, detail="Model not loaded")
    
    # Check features length
    if len(transaction.v_features) != 28:
        raise HTTPException(status_code=400, detail="Exactly 28 V-features are required")
    
    # Prepare input
    features = np.array(transaction.v_features + [transaction.amount]).reshape(1, -1)
    
    # Scale
    features_scaled = scaler.transform(features)
    
    # Predict
    prediction = model.predict(features_scaled)[0]
    probability = model.predict_proba(features_scaled)[0][1]
    
    return {
        "is_fraud": bool(prediction),
        "fraud_probability": float(probability)
    }

@app.get("/health")
async def health():
    return {"status": "ok", "model_loaded": model is not None}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
