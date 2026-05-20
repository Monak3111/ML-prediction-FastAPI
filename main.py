from fastapi import FastAPI
import numpy as np
import joblib

from database import engine, SessionLocal, Base
from models import PredictionLog
from schemas import PredictionInput
from logger import logger

# Create DB tables
Base.metadata.create_all(bind=engine)

# FastAPI app
app = FastAPI()

# Load model
model = joblib.load("model.pkl")

# Home route
@app.get("/")
def home():

    return {
        "message": "ML Prediction API Running"
    }

# Health check
@app.get("/health")
def health():

    return {
        "status": "healthy"
    }

# Prediction endpoint
@app.post("/predict")
def predict(data: PredictionInput):

    # Convert input to numpy
    features = np.array(data.features).reshape(1, -1)

    # Predict
    prediction = model.predict(features)

    # Save to DB
    db = SessionLocal()

    log = PredictionLog(
        prediction=str(int(prediction[0]))
    )

    db.add(log)
    db.commit()

    # Logging
    logger.info(f"Prediction: {prediction[0]}")

    return {
        "prediction": int(prediction[0])
    }

# Metrics endpoint
@app.get("/metrics")
def metrics():

    db = SessionLocal()

    total_predictions = db.query(
        PredictionLog
    ).count()

    return {
        "total_predictions": total_predictions
    }