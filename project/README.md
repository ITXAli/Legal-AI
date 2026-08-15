# Advocate AI — Infrastructure (Module 0)

This repository contains the infrastructure skeleton for a FastAPI backend.

Quick start (development):

1. Copy `.env.example` to `.env` and set a real `API_KEY` (do not commit secrets).

2. Create a virtual environment and install dependencies:

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

3. Run the app:

```bash
uvicorn app.main:app --reload
```

Testing:

```bash
pytest -q
```

Docker build and run:

```bash
docker build -t advocate-infra .
docker run -e API_KEY=$API_KEY -p 8000:8000 advocate-infra
```

Security note: Never use example or placeholder secrets in production. Provide
secrets via your environment or a secrets management system; do not bake them
into images or source control.
