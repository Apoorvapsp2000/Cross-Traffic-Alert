from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI(title="Cross Traffic Alert API")

# Load trained model
model = joblib.load("cta_model.pkl")

# Input schema
class InputData(BaseModel):
    distance: float
    velocity: float
    angle: float

@app.post("/predict")
def predict(data: InputData):
    # Prepare input for model
    X_new = np.array([[data.distance, data.velocity, data.angle]])
    
    # Make prediction
    pred = model.predict(X_new)[0]
    
    # Action mapping
    action = "ALERT" if pred == 1 else "NO_ALERT"
    return {"action": action}
