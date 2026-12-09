# Lab 07 — Used Car Price Estimator

A small web application that saves and serves the **Lab 06 Task 6 Multiple Linear Regression model** trained on the supplied cleaned Pakistan used-cars dataset. Frontend: HTML/CSS/JavaScript. API: FastAPI. Model persistence: Joblib. Deployment target: Vercel.

## Included
- `saved-model/model.joblib`: fitted Lab 06 full model (not retrained at prediction time).
- `metadata.json`, `input_schema.json`, `metrics.json`: model/data/feature notes and held-out metrics.
- `api/main.py`, `schemas.py`, `service.py`: FastAPI app, validation and prediction service.
- `GET /api/health`, `GET /api/options`, `POST /api/predict`.
- `ui/index.html`, `styles.css`, `app.js`: responsive frontend, API-driven choices, progress/error/result states.
- `tests/`: basic prediction test.
- `pakistan_used_cars_clean.csv`: supplied source dataset for reproducibility.

## Run locally
Python 3.11 recommended. From the project root:
```bash
pip install -r requirements.txt
uvicorn api.main:app --reload
```
Open `http://127.0.0.1:8000/docs` for API documentation. For local frontend testing, serve `ui/` and change `API_BASE` in `ui/app.js` to `http://127.0.0.1:8000` (then ensure CORS is enabled; it is).

## Deploy to Vercel
1. Upload this folder to a GitHub repository.
2. Import the repository into Vercel and deploy using the included `vercel.json`.
3. After deployment, check `/api/health`, `/api/options`, and `/api/docs`.
4. Open the root URL and make a test prediction.
5. Submit the deployed URL and the GitHub repository URL with all source files.

The included Vercel configuration is a deployment starting point; verify the current Vercel Python runtime/build behavior during deployment. If Vercel rejects the Python function configuration or the bundled model size/runtime, deploy the FastAPI API as a separate Python service and set `API_BASE` in `ui/app.js` to that public API URL.

## Model limitations
The model uses Age, mileage in thousands, CNG indicator and one-hot car model, matching Lab 06 Task 6. The training subset is restricted to the six selected models, Cash listings, 2005–2018, Petrol/CNG, 1–40 lakh and 1,000–300,000 km. Actual price also depends on condition, accident history, maintenance and other omitted factors. This is an educational estimate, not a guaranteed market price.
