# IPO Insight

Live Indian IPO analytics and allotment estimator. The project is accuracy-first: unverified values are stored as NULL and rendered as unavailable rather than guessed.

## Run locally

Backend:

```powershell
cd backend
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload
```

Frontend:

```powershell
cd frontend
npm install
npm run dev
```

Open http://localhost:3000. API docs are available at http://127.0.0.1:8000/swagger.

## Architecture

The backend owns provider access and exposes only versioned `/api/v1` routes. Provider interfaces live in `backend/app/providers`; the default manual providers return no values. GMP is intentionally unavailable until an owner-confirmed source or admin manual-entry path is configured. The initial prediction engine is pure, rule-based listing math in `backend/app/prediction`.

Celery, PostgreSQL, Redis, authentication, migrations, admin workflows, and additional endpoint persistence are reserved for the next implementation phase; Docker is included as an environment target once those services are configured. No production demo data is included.

## Integrity and disclaimer

All values must be source-backed, timestamped, and freshness-labelled. The app never substitutes zero for missing data. IPO Insight provides estimates and market information for educational and informational purposes only. Allotment probabilities, GMP-based listing estimates, expected profits, scores and risk assessments are not guaranteed. Actual allotment, listing price and returns may differ significantly. GMP is an unofficial market indicator. Users should independently verify information and make their own investment decisions.
