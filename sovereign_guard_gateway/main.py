"""Copyright (c) 2026 Devin B. Royal. All Rights Reserved.

File: app/main.py
"""

from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
from .routers import privacy, routing, ui

app = FastAPI(
    title="SovereignGuard AI Gateway",
    version="0.1.0",
    description="Enterprise-grade Privacy Enforcement + Multi-AI Routing API",
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

app.include_router(privacy.router, prefix="/api/v1/privacy", tags=["privacy"])
app.include_router(routing.router, prefix="/api/v1/routing", tags=["routing"])
app.include_router(ui.router)

@app.get("/health", tags=["system"])
def health_check():
    return {"status": "ok", "service": "sovereign_guard_gateway"}

@app.get("/", response_class=JSONResponse, tags=["system"])
def root():
    return {
        "service": "SovereignGuard AI Gateway",
        "status": "online",
        "docs": "/docs",
        "ui": "/ui",
        "meta": "/meta",
        "owner": "Devin B. Royal",
    }

@app.get("/meta", response_class=JSONResponse, tags=["system"])
def meta():
    return {
        "name": "SovereignGuard AI Gateway",
        "description": "Policy-enforced AI routing with provable privacy and full auditability.",
        "version": "0.1.0",
        "owner": "Devin B. Royal",
        "routes": {
            "health": "/health",
            "docs": "/docs",
            "ui": "/ui",
            "privacy": "/api/v1/privacy",
            "routing": "/api/v1/routing",
        },
    }
