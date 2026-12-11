from pathlib import Path
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from api.schemas import RoyalWheelsPredictRequest, RoyalWheelsPredictResponse
from api.service import RoyalWheelsService

app = FastAPI(
    title="Royal Wheels — Luxury Car Valuation API",
    version="1.0.0",
    description="Royal Wheels valuation service powered by multiple linear regression on Pakistan used cars data.",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

service = RoyalWheelsService()


@app.get("/health")
@app.get("/api/health")
def health() -> dict:
    return {"status": "ok", "model_name": service.model_name}


@app.get("/options")
@app.get("/api/options")
def options() -> dict:
    return service.options()


@app.post("/predict", response_model=RoyalWheelsPredictResponse)
@app.post("/api/predict", response_model=RoyalWheelsPredictResponse)
def predict(payload: RoyalWheelsPredictRequest) -> RoyalWheelsPredictResponse:
    try:
        res = service.predict(
            brand=payload.brand,
            model=payload.model,
            year=payload.year,
            condition=payload.condition,
            fuel=payload.fuel,
            registered_city=payload.registered_city,
            kms_driven=payload.kms_driven,
            sale_type=payload.sale_type,
        )
        return RoyalWheelsPredictResponse(**res)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc


PUBLIC_DIR = Path(__file__).resolve().parent.parent / "public"
if PUBLIC_DIR.exists():
    app.mount("/", StaticFiles(directory=str(PUBLIC_DIR), html=True), name="public")
