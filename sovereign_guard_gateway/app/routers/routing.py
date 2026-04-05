"""Copyright (c) 2026 Devin B. Royal. All Rights Reserved.

File: app/routers/routing.py
"""

import uuid
from typing import Dict
from fastapi import APIRouter, Depends, HTTPException
from ..core.auth import require_api_key
from ..models.routing import (
    ModelConfig,
    RoutingProfile,
    RoutingRequest,
    RoutingDecision,
    RoutingExecutionResult,
)
from ..models.privacy import EnforcementResult
from . import privacy as privacy_router

router = APIRouter()

_MODELS: Dict[str, ModelConfig] = {}
_PROFILES: Dict[str, RoutingProfile] = {}

# Seed some example models for now
_MODELS["gpt-4o"] = ModelConfig(
    name="gpt-4o",
    provider="openai",
    max_tokens=16000,
    cost_tier="high",
    allowed_data_classes=["non-sensitive", "internal"],
)
_MODELS["local-llm"] = ModelConfig(
    name="local-llm",
    provider="local",
    max_tokens=4096,
    cost_tier="low",
    allowed_data_classes=["sensitive", "regulated"],
)

@router.get("/models")
def list_models(api_key: str = Depends(require_api_key)):
    return list(_MODELS.values())

@router.post("/profiles", response_model=RoutingProfile)
def upsert_profile(profile: RoutingProfile, api_key: str = Depends(require_api_key)):
    _PROFILES[profile.id] = profile
    return profile

def _choose_model(profile: RoutingProfile) -> ModelConfig:
    # Extremely simplified routing logic; replace with real policy-aware engine
    for m in _MODELS.values():
        if m.provider in profile.preferred_providers:
            return m
    # fallback
    return next(iter(_MODELS.values()))

@router.post("/test", response_model=RoutingDecision)
def test_route(req: RoutingRequest, api_key: str = Depends(require_api_key)):
    profile = _PROFILES.get(req.routing_profile_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Routing profile not found")

    chosen = _choose_model(profile)
    trace_id = str(uuid.uuid4())

    return RoutingDecision(
        chosen_model=chosen.name,
        reason="matched preferred providers",
        policy_id=req.policy_id,
        routing_profile_id=req.routing_profile_id,
        trace_id=trace_id,
    )

@router.post("/execute", response_model=RoutingExecutionResult)
def execute_route(req: RoutingRequest, api_key: str = Depends(require_api_key)):
    # 1) Enforce privacy first
    enforcement = privacy_router.enforce_privacy(
        req, api_key=api_key  # type: ignore
    )
    assert isinstance(enforcement, EnforcementResult)

    # 2) Choose model
    profile = _PROFILES.get(req.routing_profile_id)
    if not profile:
        raise HTTPException(status_code=404, detail="Routing profile not found")
    chosen = _choose_model(profile)

    # 3) Call model (placeholder)
    model_response = {
        "model": chosen.name,
        "provider": chosen.provider,
        "echo": enforcement.redacted_payload,
        "note": "Replace with real model invocation.",
    }

    decision = RoutingDecision(
        chosen_model=chosen.name,
        reason="matched preferred providers",
        policy_id=req.policy_id,
        routing_profile_id=req.routing_profile_id,
        trace_id=enforcement.trace_id,
    )

    return RoutingExecutionResult(
        decision=decision,
        model_response=model_response,
        redacted_payload=enforcement.redacted_payload,
        audit_ref=enforcement.trace_id,
    )

