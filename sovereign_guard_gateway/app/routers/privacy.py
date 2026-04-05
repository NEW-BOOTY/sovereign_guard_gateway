"""Copyright (c) 2026 Devin B. Royal. All Rights Reserved."""

"""File: app/routers/privacy.py
"""

import uuid
from typing import Dict
from fastapi import APIRouter, Depends, HTTPException
from ..core.auth import require_api_key
from ..models.privacy import (
    PrivacyPolicy,
    EnforcementRequest,
    EnforcementResult,
)

router = APIRouter()

# In-memory stores for prototype; replace with DB
_POLICIES: Dict[str, PrivacyPolicy] = {}
_AUDIT_LOG: Dict[str, Dict] = {}

@router.post("/policies", response_model=PrivacyPolicy)
def upsert_policy(policy: PrivacyPolicy, api_key: str = Depends(require_api_key)):
    _POLICIES[policy.id] = policy
    return policy

@router.get("/policies/{policy_id}", response_model=PrivacyPolicy)
def get_policy(policy_id: str, api_key: str = Depends(require_api_key)):
    policy = _POLICIES.get(policy_id)
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")
    return policy

def _apply_field_rules(policy: PrivacyPolicy, payload: Dict) -> Dict:
    redacted = dict(payload)
    for rule in policy.field_rules:
        if rule.field in redacted:
            value = str(redacted[rule.field])
            if rule.action == "mask":
                if rule.preserve_last > 0:
                    redacted[rule.field] = (
                        rule.mask_char * max(0, len(value) - rule.preserve_last)
                        + value[-rule.preserve_last :]
                    )
                else:
                    redacted[rule.field] = rule.mask_char * len(value)
            elif rule.action == "redact":
                redacted[rule.field] = "[REDACTED]"
            elif rule.action == "hash":
                # placeholder; replace with real hashing
                redacted[rule.field] = f"hash::{abs(hash(value))}"
    return redacted

@router.post("/enforce", response_model=EnforcementResult)
def enforce_privacy(req: EnforcementRequest, api_key: str = Depends(require_api_key)):
    policy = _POLICIES.get(req.policy_id)
    if not policy:
        raise HTTPException(status_code=404, detail="Policy not found")

    trace_id = str(uuid.uuid4())
    redacted_payload = _apply_field_rules(policy, req.payload)

    decisions = {
        "policy_id": policy.id,
        "jurisdiction": policy.jurisdiction,
        "actor_role": req.actor_role,
        "rules_applied": [r.field for r in policy.field_rules],
    }

    result = EnforcementResult(
        policy_id=policy.id,
        actor_id=req.actor_id,
        actor_role=req.actor_role,
        jurisdiction=policy.jurisdiction,
        redacted_payload=redacted_payload,
        decisions=decisions,
        trace_id=trace_id,
    )

    _AUDIT_LOG[trace_id] = {
        "result": result.dict(),
        "raw_payload": req.payload,
    }

    return result

@router.get("/audits/{trace_id}")
def get_audit(trace_id: str, api_key: str = Depends(require_api_key)):
    audit = _AUDIT_LOG.get(trace_id)
    if not audit:
        raise HTTPException(status_code=404, detail="Audit record not found")
    return audit
