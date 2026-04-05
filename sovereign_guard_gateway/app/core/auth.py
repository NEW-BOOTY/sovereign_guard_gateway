"""Copyright (c) 2025 Devin B. Royal. All Rights Reserved."""

"""File: app/core/auth.py"""

from fastapi import Header, HTTPException, status

API_KEY_HEADER = "x-api-key"  # simple placeholder; replace with real IAM later

def require_api_key(x_api_key: str = Header(..., alias=API_KEY_HEADER)):
    # TODO: integrate with real key store / IAM
    if x_api_key != "dev-secret-key":
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or missing API key",
        )
    return x_api_key
