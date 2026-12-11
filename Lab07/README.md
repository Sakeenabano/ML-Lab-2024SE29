# Royal Wheels — Used Car Price Estimator

A responsive premium-style Pakistan used-car price estimation website using the original saved model from Lab 06.

## Included
- `saved-model/model.joblib`: original Lab 06 saved model, reused without retraining.
- `saved-model/input_schema.json`: the exact supported model, fuel, year and kilometre choices.
- `pakistan_used_cars_clean.csv`: supplied dataset.
- `api/`: FastAPI health, options and prediction endpoints.
- `ui/`: responsive Royal Wheels frontend with a Dubai-inspired city skyline and luxury SUV illustration.
- `tests/`: service test.
- `screenshots/`: instructions for capturing genuine screenshots after running the app.

## Run locally
```bash
python -m venv .venv
# Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
uvicorn api.main:app --reload
```
Open `http://127.0.0.1:8000/docs` for API documentation.

## API
- `GET /api/health`
- `GET /api/options`
- `POST /api/predict`
- 

## Deploy to Vercel
Import this project repository in Vercel and keep `vercel.json`. After deployment, verify `/api/health`, `/api/options`, and `/api/docs`.

The website uses the original Lab 06 model and only presents the options defined in its saved input schema. The visual design does not change the model or its predictions.
https://mllab07deployment.vercel.app/
