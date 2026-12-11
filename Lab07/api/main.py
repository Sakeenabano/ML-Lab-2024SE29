from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from .schemas import PredictionRequest, PredictionResponse
from .service import options, predict_price

app = FastAPI(title="Used Car Price Estimator", version="1.0.0")
app.add_middleware(CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"])

@app.get("/health")
@app.get("/api/health")
def health():
    return {"status": "ready", "model_loaded": True}

@app.get("/options")
@app.get("/api/options")
def get_options():
    return options()

@app.post("/predict", response_model=PredictionResponse)
@app.post("/api/predict", response_model=PredictionResponse)
def predict(request: PredictionRequest):
    allowed = options()
    if request.model not in allowed["brand_model_choices"]:
        raise HTTPException(status_code=422, detail="Please choose a supported car model.")
    if request.fuel not in allowed["fuel_choices"]:
        raise HTTPException(status_code=422, detail="Fuel must be Petrol or CNG.")
    estimate = predict_price(request.year, request.km, request.model, request.fuel)
    return PredictionResponse(estimate_lakh=round(estimate, 2), estimate_pkr=round(estimate * 100000), warning="Estimate is based on Lab 06 training data; actual prices vary with condition and other factors.")
