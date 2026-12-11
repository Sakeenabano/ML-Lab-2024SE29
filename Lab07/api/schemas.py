from pydantic import BaseModel, Field

class PredictionRequest(BaseModel):
    year: int = Field(ge=2005, le=2018)
    km: int = Field(ge=1000, le=300000)
    model: str
    fuel: str

class PredictionResponse(BaseModel):
    estimate_lakh: float
    estimate_pkr: int
    currency: str = "PKR"
    warning: str | None = None
