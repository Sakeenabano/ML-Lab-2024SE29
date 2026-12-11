import json
from datetime import datetime, timezone
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

DATA_PATH = Path("pakistan_used_cars_clean.csv")
OUT_DIR = Path("saved_model")
OUT_DIR.mkdir(parents=True, exist_ok=True)


def main() -> None:
    df = pd.read_csv(DATA_PATH)

    clean = df[
        (df["Year"].between(1995, 2020))
        & (df["Price_lakh"].between(1, 200))
        & (df["KMs Driven"].between(1, 400000))
    ].copy()

    clean["KM_k"] = clean["KMs Driven"] / 1000.0
    clean["Age"] = 2026 - clean["Year"]
    clean["Brand_Model"] = clean["Brand"] + " | " + clean["Model"]

    bm_counts = clean["Brand_Model"].value_counts()
    valid_bm = bm_counts[bm_counts >= 5].index.tolist()
    clean["Brand_Model_Clean"] = np.where(
        clean["Brand_Model"].isin(valid_bm),
        clean["Brand_Model"],
        clean["Brand"] + " | Other",
    )

    brand_models_map = {
        brand: sorted(grp["Model"].unique().tolist())
        for brand, grp in clean.groupby("Brand")
    }

    brands_list = sorted(brand_models_map.keys())
    conditions_list = ["Used", "New"]
    fuels_list = sorted(clean["Fuel"].unique().tolist())
    cities_list = sorted(clean["Registered City"].unique().tolist())
    sale_types_list = sorted(clean["Transaction Type"].unique().tolist())

    cat_cols = [
        "Brand",
        "Brand_Model_Clean",
        "Condition",
        "Fuel",
        "Registered City",
        "Transaction Type",
    ]
    num_cols = ["Age", "KM_k"]

    X = clean[num_cols + cat_cols]
    y = clean["Price_lakh"]
    y_log = np.log1p(y)

    X_train, X_test, y_train, y_test, yl_train, yl_test = train_test_split(
        X, y, y_log, test_size=0.2, random_state=42
    )

    preprocessor = ColumnTransformer([
        ("num", StandardScaler(), num_cols),
        ("cat", OneHotEncoder(handle_unknown="ignore"), cat_cols),
    ])

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("regressor", Ridge(alpha=0.5)),
    ])

    pipeline.fit(X_train, yl_train)
    test_preds_lakh = np.expm1(pipeline.predict(X_test))

    mae_lakh = float(mean_absolute_error(y_test, test_preds_lakh))
    rmse_lakh = float(np.sqrt(mean_squared_error(y_test, test_preds_lakh)))
    r2 = float(r2_score(y_test, test_preds_lakh))

    model_stats = {}
    for bm, grp in clean.groupby("Brand_Model_Clean"):
        model_stats[bm] = {
            "count": int(len(grp)),
            "median_lakh": round(float(grp["Price_lakh"].median()), 2),
            "p10_lakh": round(float(grp["Price_lakh"].quantile(0.10)), 2),
            "p90_lakh": round(float(grp["Price_lakh"].quantile(0.90)), 2),
        }

    artifact = {
        "model_name": "Royal Wheels",
        "pipeline": pipeline,
        "valid_brand_models": valid_bm,
        "brand_models_map": brand_models_map,
        "brands": brands_list,
        "conditions": conditions_list,
        "fuels": fuels_list,
        "cities": cities_list,
        "sale_types": sale_types_list,
        "year_min": 1995,
        "year_max": 2020,
        "km_min": 1,
        "km_max": 400000,
        "reference_year": 2026,
        "model_stats": model_stats,
    }

    joblib.dump(artifact, OUT_DIR / "royal_wheels.joblib", compress=3)
    print(f"Saved Royal Wheels model -> MAE: {mae_lakh:.4f}, RMSE: {rmse_lakh:.4f}, R2: {r2:.4f}")


if __name__ == "__main__":
    main()
