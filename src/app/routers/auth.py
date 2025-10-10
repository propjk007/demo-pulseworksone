# File: src/app/routers/auth.py
from typing import Dict, Any
from fastapi import APIRouter, Depends, HTTPException, status
from pydantic import BaseModel
from app.auth.security import (
    create_access_token,
    get_current_principal,
)

router = APIRouter(prefix="/auth", tags=["auth"])


class LoginRequest(BaseModel):
    username: str
    password: str


@router.post("/login")
def login(payload: LoginRequest) -> Dict[str, str]:
    # MVP demo: replace with real user lookup and password verify
    username = payload.username.strip().lower()
    password_ok = payload.password == "password"
    if username not in {"admin", "user"} or not password_ok:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid credentials"
        )
    role = "admin" if username == "admin" else "user"
    token = create_access_token(subject=username, role=role)
    return {"access_token": token, "token_type": "bearer"}


@router.get("/whoami")
def whoami(
    principal: Dict[str, Any] = Depends(get_current_principal),
) -> Dict[str, str]:
    return {"sub": str(principal["sub"]), "role": str(principal["role"])}
