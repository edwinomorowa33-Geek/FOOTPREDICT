from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import json
import os
import joblib
import numpy as np

# --- Paths and model ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "Value_model_Alpha.pkl")
model = joblib.load(MODEL_PATH)

app = FastAPI()

# Allow CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Data structure ---
class PlayerData(BaseModel):
    height: float
    age: float
    ball_control: float
    fk_acc: float
    defending: float
    passing: float
    goalkeeping: float
    pace: float
    attacking: float

# File to store latest data
DATA_FILE = "player_data.json"

@app.post("/collect-data")
async def collect_data(player: PlayerData):  # <-- use PlayerData here
    data = player.dict()

    # Overwrite the JSON file
    with open(DATA_FILE, "w") as f:
        json.dump(data, f, indent=4)

    # Convert data to the format your model expects
    features = [[
        data["height"],
        data["age"],
        data["ball_control"],
        data["fk_acc"],
        data["defending"],
        data["passing"],
        data["goalkeeping"],
        data["pace"],
        data["attacking"]
    ]]

    # Make prediction
    predicted_value = model.predict(features)[0]
    
    predicted_value = round(predicted_value) 

    print("Player data saved:", DATA_FILE)
    print("Predicted Value:", predicted_value)  # This will show in your console

    return {
        "status": "success",
        "received": data,
        "predicted_value": predicted_value
    }
    
