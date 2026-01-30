from __future__ import annotations

import os
import time
from typing import Any

from fastapi import FastAPI

app = FastAPI(title="FastAPI Demo Service", version="0.1.0")
_STARTED_AT = time.time()


@app.get("/healthz")
def healthz() -> dict[str, Any]:
    return {
        "status": "ok",
        "uptime_s": round(time.time() - _STARTED_AT, 3),
    }


@app.get("/")
def root() -> dict[str, Any]:
    return {
        "service": "fastapi-demo",
        "message": "hello",
        "env": os.getenv("APP_ENV", "dev"),
    }
