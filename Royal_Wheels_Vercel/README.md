# Royal Wheels — Bespoke Car Valuation (Lab 07 · GitHub + Vercel Ready)

Pre-trained **Royal Wheels** multiple linear regression model (built from Lab 06 on `pakistan_used_cars_clean.csv`) packaged for direct **GitHub → Vercel** deployment.

## Project Structure
- `api/index.py` — Vercel FastAPI serverless entrypoint (`/api/health`, `/api/options`, `/api/predict`)
- `api/schemas.py` & `api/service.py` — Request validation & Royal Wheels valuation service
- `public/index.html`, `public/styles.css`, `public/app.js` — Luxury obsidian & gold front-end UI
- `saved_model/royal_wheels.joblib` — Pre-trained & compressed Royal Wheels model artifact (included so Vercel needs no training at deploy time)
- `vercel.json` — Routes `/api/*` to FastAPI and serves `public/` as static frontend
- `train_royal_wheels.py` — Script used to train and export `saved_model/`

## Deploy to Vercel via GitHub
1. Extract this ZIP and push all files inside `royal_wheels_vercel/` to a GitHub repository.
2. Go to [Vercel](https://vercel.com), click **Add New → Project**, and import your GitHub repository.
3. Leave Framework Preset as **Other** (Vercel automatically detects `vercel.json`, `public/`, and `api/index.py`) and click **Deploy**.
4. Once live, open your Vercel URL (`https://<your-project>.vercel.app`).

## Run Locally
```bash
pip install -r requirements.txt
uvicorn api.index:app --reload --port 8000
```
