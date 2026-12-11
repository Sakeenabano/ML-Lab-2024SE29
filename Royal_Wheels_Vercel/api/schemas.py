from typing import Literal
from pydantic import BaseModel, Field


class RoyalWheelsPredictRequest(BaseModel):
    brand: str = Field(..., min_length=1, description="Car brand")
    model: str = Field(..., min_length=1, description="Car model")
    year: int = Field(..., ge=1995, le=2020, description="Manufacturing year (1995-2020)")
    condition: Literal["Used", "New"] = Field(..., description="Vehicle condition")
    fuel: str = Field(..., min_length=1, description="Fuel type")
    registered_city: str = Field(..., min_length=1, description="Registered city")
    kms_driven: int = Field(..., ge=1, le=400000, description="Mileage in kilometers")
    sale_type: str = Field(..., min_length=1, description="Transaction / sale type")


class RoyalWheelsPredictResponse(BaseModel):
    model_name: str = "Royal Wheels"
    estimate_lakh: float
    estimate_pkr: int
    currency: str = "PKR"
    mae_lakh: float
    range_lakh: list[float]
    market_band_lakh: list[float] | None = None
    sample_listings: int = 0
    warning: str | None = None
