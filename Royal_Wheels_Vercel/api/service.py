import json
from pathlib import Path
import joblib
import numpy as np
import pandas as pd

BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / "saved_model"


class RoyalWheelsService:
    def __init__(self) -> None:
        artifact = joblib.load(MODEL_DIR / "royal_wheels.joblib")
        self.model_name = artifact.get("model_name", "Royal Wheels")
        self.pipeline = artifact["pipeline"]
        self.valid_brand_models = set(artifact["valid_brand_models"])
        self.brand_models_map = artifact["brand_models_map"]
        self.brands = artifact["brands"]
        self.conditions = artifact["conditions"]
        self.fuels = artifact["fuels"]
        self.cities = artifact["cities"]
        self.sale_types = artifact["sale_types"]
        self.year_min = artifact["year_min"]
        self.year_max = artifact["year_max"]
        self.km_min = artifact["km_min"]
        self.km_max = artifact["km_max"]
        self.reference_year = artifact.get("reference_year", 2026)
        self.model_stats = artifact.get("model_stats", {})

        metrics_path = MODEL_DIR / "metrics.json"
        self.metrics = json.loads(metrics_path.read_text(encoding="utf-8")) if metrics_path.exists() else {}
        self.mae_lakh = float(self.metrics.get("test_mae_lakh", 1.68))

    def options(self) -> dict:
        return {
            "model_name": self.model_name,
            "brands": self.brands,
            "brand_models": self.brand_models_map,
            "conditions": self.conditions,
            "fuels": self.fuels,
            "cities": self.cities,
            "sale_types": self.sale_types,
            "year_min": self.year_min,
            "year_max": self.year_max,
            "km_min": self.km_min,
            "km_max": self.km_max,
            "metrics": self.metrics,
        }

    def predict(
        self,
        brand: str,
        model: str,
        year: int,
        condition: str,
        fuel: str,
        registered_city: str,
        kms_driven: int,
        sale_type: str,
    ) -> dict:
        if brand not in self.brands:
            raise ValueError(f"Unsupported brand '{brand}'.")

        allowed_models = self.brand_models_map.get(brand, [])
        if model not in allowed_models:
            raise ValueError(f"Model '{model}' does not belong to brand '{brand}'.")

        bm_raw = f"{brand} | {model}"
        bm_clean = bm_raw if bm_raw in self.valid_brand_models else f"{brand} | Other"

        age = self.reference_year - year
        km_k = kms_driven / 1000.0

        row = pd.DataFrame([{
            "Age": age,
            "KM_k": km_k,
            "Brand": brand,
            "Brand_Model_Clean": bm_clean,
            "Condition": condition,
            "Fuel": fuel,
            "Registered City": registered_city,
            "Transaction Type": sale_type,
        }])

        pred_log = float(self.pipeline.predict(row)[0])
        raw_lakh = float(np.expm1(pred_log))
        estimate_lakh = round(max(0.5, raw_lakh), 2)
        estimate_pkr = int(round(estimate_lakh * 100_000))

        low_lakh = round(max(0.5, estimate_lakh - self.mae_lakh), 2)
        high_lakh = round(estimate_lakh + self.mae_lakh, 2)

        stats = self.model_stats.get(bm_clean)
        market_band = [stats["p10_lakh"], stats["p90_lakh"]] if stats else None
        sample_count = stats["count"] if stats else 0

        notes: list[str] = []
        if bm_clean.endswith("| Other"):
            notes.append("Limited listings for this exact variant; grouped under brand-level reference.")
        if condition == "New" and kms_driven > 20_000:
            notes.append("Selected New condition with high mileage (>20,000 km).")
        if kms_driven > 250_000:
            notes.append("High odometer reading (>250,000 km); physical inspection strongly affects price.")

        return {
            "model_name": self.model_name,
            "estimate_lakh": estimate_lakh,
            "estimate_pkr": estimate_pkr,
            "currency": "PKR",
            "mae_lakh": round(self.mae_lakh, 2),
            "range_lakh": [low_lakh, high_lakh],
            "market_band_lakh": market_band,
            "sample_listings": sample_count,
            "warning": " ".join(notes) if notes else None,
        }
