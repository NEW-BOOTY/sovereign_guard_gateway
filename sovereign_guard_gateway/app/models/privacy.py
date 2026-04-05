"""Copyright (c) 2026 Devin B. Royal. All Rights Reserved."""
"""File: app/models/privacy.py"""
from typing import List, Optional, Dict, Any
from pydantic import BaseModel

class FieldRule(BaseModel):
    field: str
    action: str  # e.g. "mask", "redact", "hash"
    mask_char: str = "*"
    preserve_last: int = 0

class PrivacyPolicy(BaseModel):
    id: str
    name: str
    jurisdiction: str
    allowed_roles: List[str]
    field_rules: List[FieldRule]

class EnforcementRequest(BaseModel):
    policy_id: str
    payload: Dict[str, Any]
    actor_id: str
    actor_role: str

class EnforcementResult(BaseModel):
    policy_id: str
    actor_id: str
    actor_role: str
    jurisdiction: str
    redacted_payload: Dict[str, Any]
    decisions: Dict[str, Any]
    trace_id: str
