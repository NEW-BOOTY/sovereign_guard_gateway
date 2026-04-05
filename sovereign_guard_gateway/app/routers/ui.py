"""Copyright (c) 2026 Devin B. Royal. All Rights Reserved.

File: app/routers/ui.py
"""

from fastapi import APIRouter, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

templates = Jinja2Templates(directory="app/templates")

router = APIRouter()

@router.get("/ui", response_class=HTMLResponse, tags=["ui"])
async def sovereignguard_ui(request: Request):
    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "service_name": "SovereignGuard AI Gateway",
            "tagline": "Policy-enforced AI routing with provable privacy and full auditability.",
        },
    )
