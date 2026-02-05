# Market Orchestrator Service

This repo contains:
- **Backend Orchestrator (FastAPI)**: routes and aggregation.
- **Market UI (Next.js)**: frontend app.
- **External agents**: screener strategy and fundamentals ingestion (run via Docker from their own repo roots).

## Prerequisites
- Python 3.10+
- Node.js 18+
- Docker

## Start The Orchestrator API
From the repo root:
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python -m uvicorn backend.main:app --host 0.0.0.0 --port 8000 --reload
```

The API will be available at:
```
http://localhost:8000
```

## Start The UI
From the repo root:
```bash
cd market-ui
npm install
npm run dev
```

The UI will be available at:
```
http://localhost:3000
```

## Run Agent - Screener Strategy
Run these commands **from the screener-strategy project root**:
```bash
docker build --no-cache -t screener-strategy .
docker run -p 8001:8000 screener-strategy
```

## Run Agent - Screener Fundamental Data Ingestion
Run these commands **from the fundamentals-ingestion project root**:
```bash
docker build --no-cache -t fundamentals-ingestion .
docker run -p 8002:8000 fundamentals-ingestion
```

## Quick Health Check
Once all services are running:
- Orchestrator health: `http://localhost:8000/health`
- UI: `http://localhost:3000`
