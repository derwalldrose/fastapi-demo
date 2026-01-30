# fastapi-demo

A tiny FastAPI demo service.

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

Open:
- http://127.0.0.1:8000/
- http://127.0.0.1:8000/healthz
- http://127.0.0.1:8000/docs

## Docker

```bash
docker build -t fastapi-demo:local .
docker run --rm -p 8000:8000 fastapi-demo:local
```
