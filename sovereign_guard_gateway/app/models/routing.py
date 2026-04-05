"""Copyright (c) 2026 Devin B. Royal. All Rights Reserved."""

from typing import Dict, Any, List
from pydantic import BaseModel

class ModelConfig(BaseModel):
    name: str
    provider: str
    max_tokens: int
    cost_tier: str
    allowed_data_classes: List[str]

class RoutingProfile(BaseModel):
    id: str
    name: str
    preferred_providers: List[str]
    max_cost_tier: str
    require_private_model_for_sensitive: bool = True

class RoutingRequest(BaseModel):
    policy_id: str
    routing_profile_id: str
    payload: Dict[str, Any]
    actor_id: str
    actor_role: str

class RoutingDecision(BaseModel):
    chosen_model: str
    reason: str
    policy_id: str
    routing_profile_id: str
    trace_id: str

class RoutingExecutionResult(BaseModel):
    decision: RoutingDecision
    model_response: Dict[str, Any]
    redacted_payload: Dict[str, Any]
    audit_ref: str
