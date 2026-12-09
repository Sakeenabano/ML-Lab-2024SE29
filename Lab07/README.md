# CarVista — Used Car Price Estimator (Lab 07)

A responsive front end and FastAPI service for the Lab 06 saved machine-learning model.

## Project structure

- `ui/` — responsive HTML/CSS/JavaScript interface with mountain-and-car hero illustration
- `api/` — FastAPI routes, request/response schemas, model service, and Vercel entry point
- `saved-model/` — saved Lab 06 model, input schema, metadata, and metrics
- `pakistan_used_cars_clean.csv` — supplied dataset
- `tests/` — service test
- `vercel.json` — Vercel routing/build configuration

## Run locally

```bash
python -m pip install -r requirements.txt
uvicorn api.main:app --reload
```

Open `http://127.0.0.1:8000/docs` for the API docs. The front end is in `ui/`; when running locally, serve it from the same origin or configure `API_BASE` in `ui/app.js` to the API origin.

## API checks

- `GET /health` and `GET /api/health`
- `GET /options` and `GET /api/options`
- `POST /predict` and `POST /api/predict`

## Deploy on Vercel

Import the repository into Vercel and deploy from the project root. After deployment, verify `/api/health` and `/api/options`. If the Python function fails, inspect Vercel Runtime Logs; the UI now displays the HTTP status instead of only a generic reachability message.

## Model limitation

The saved Lab 06 model was trained with a limited set of six model categories and the features represented in `saved-model/input_schema.json`. The UI intentionally exposes only those model categories for prediction. The full CSV may contain additional brands/models and columns, but they cannot be treated as supported predictions without retraining and validating a compatible model. The displayed estimate is educational and is not a guaranteed market price.
