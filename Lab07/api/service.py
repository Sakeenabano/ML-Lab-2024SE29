from pathlib import Path
import json
import joblib
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "saved-model" / "model.joblib"
SCHEMA_PATH = ROOT / "saved-model" / "input_schema.json"
model = joblib.load(MODEL_PATH)
SCHEMA = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
FEATURES = model.feature_names_in_.tolist()

def options():
    return SCHEMA

def predict_price(year: int, km: int, model_name: str, fuel: str):
    age = 2026 - year
    row = {"Age": age, "KM_k": km / 1000, "CNG": int(fuel == "CNG")}
    for feature in FEATURES:
        if feature.startswith("Model_"):
            row[feature] = int(model_name == feature.removeprefix("Model_"))
    frame = pd.DataFrame([[row.get(col, 0) for col in FEATURES]], columns=FEATURES)
    estimate = float(model.predict(frame)[0])
    return max(0.0, estimate)
