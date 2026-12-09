# DriveWise — Used Car Price Estimator

A responsive Pakistan used-car price estimation website built around the supplied Lab 06 saved model and the supplied `pakistan_used_cars_clean.csv` dataset.

## Included
- `saved-model/model.joblib`: saved Lab 06 model (reused; not retrained here).
- `saved-model/input_schema.json`: exact supported model/fuel/year/km choices.
- `pakistan_used_cars_clean.csv`: supplied dataset (20,496 rows).
- `api/`: FastAPI health, options and prediction endpoints.
- `ui/`: responsive HTML/CSS/JavaScript front end with mountain landscape and black front-view sedan illustration.
- `tests/`: service tests.
- `screenshots/`: screenshot capture checklist. Genuine runtime screenshots should be captured after the API is running; no fake prediction screenshot is supplied.

## Important model limitation
The dataset contains many more brands and models than the saved Lab 06 model supports. The current saved model accepts only the variants listed in `saved-model/input_schema.json`. The interface intentionally offers only those supported variants for prediction. The complete dataset is retained for provenance and future retraining; displaying every dataset variant as if this particular model could reliably predict it would be misleading.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn api.main:app --reload
```
Open `http://127.0.0.1:8000/docs` for API documentation. The static UI is in `ui/`; for a local end-to-end test serve `ui/` on the same origin with the API routes proxied to FastAPI, or deploy using the included Vercel configuration.

## API
- `GET /api/health`
- `GET /api/options`
- `POST /api/predict`

## Deploy to Vercel
Import the project repository in Vercel and keep the included `vercel.json`. After deployment, verify `/api/health`, `/api/options`, and `/api/docs`. The UI uses same-origin `/api` requests.
