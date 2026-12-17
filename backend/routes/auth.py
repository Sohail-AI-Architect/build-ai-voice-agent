"""Auth routes: signup, signin, signout, me."""
from __future__ import annotations

from fastapi import APIRouter, HTTPException, Request, Response, status
from pydantic import BaseModel, Field

from services.auth_store import (
    create_user,
    get_user_by_email,
    get_user_by_id,
    public_user,
    verify_password,
    create_token,
    verify_token,
)

router = APIRouter(prefix="/api/auth", tags=["auth"])
COOKIE_NAME = "voxai_session"


class SignupRequest(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    email: str = Field(min_length=3, max_length=200)
    password: str = Field(min_length=8, max_length=128)


class SigninRequest(BaseModel):
    email: str = Field(min_length=3, max_length=200)
    password: str = Field(min_length=1, max_length=128)


def _token_from_request(request: Request) -> str | None:
    auth = request.headers.get("authorization", "")
    if auth.lower().startswith("bearer "):
        return auth.split(" ", 1)[1].strip() or None
    return request.cookies.get(COOKIE_NAME)


def _set_session_cookie(response: Response, token: str) -> None:
    response.set_cookie(
        key=COOKIE_NAME,
        value=token,
        httponly=True,
        samesite="lax",
        secure=False,
        path="/",
        max_age=60 * 60 * 24 * 7,
    )


def _clear_session_cookie(response: Response) -> None:
    response.delete_cookie(key=COOKIE_NAME, path="/")


@router.post("/signup")
async def signup(payload: SignupRequest, response: Response):
    name = payload.name.strip()
    email = payload.email.lower().strip()
    password = payload.password
    if len(name) < 2:
        raise HTTPException(status_code=400, detail="Name is too short.")
    if "@" not in email or "." not in email.split("@")[-1]:
        raise HTTPException(status_code=400, detail="Enter a valid email address.")
    if len(password) < 8:
        raise HTTPException(status_code=400, detail="Password must be at least 8 characters.")
    try:
        user = create_user(name=name, email=email, password=password)
    except ValueError as e:
        raise HTTPException(status_code=409, detail=str(e))
    token = create_token(user)
    _set_session_cookie(response, token)
    return {"ok": True, "user": public_user(user), "token": token}


@router.post("/signin")
async def signin(payload: SigninRequest, response: Response):
    email = payload.email.lower().strip()
    if "@" not in email:
        raise HTTPException(status_code=400, detail="Enter a valid email address.")
    user = get_user_by_email(email)
    if not user or not verify_password(payload.password, user["password_hash"]):
        raise HTTPException(status_code=401, detail="Invalid email or password.")
    token = create_token(user)
    _set_session_cookie(response, token)
    return {"ok": True, "user": public_user(user), "token": token}


@router.get("/me")
async def me(request: Request):
    token = _token_from_request(request)
    if not token:
        raise HTTPException(status_code=401, detail="Not signed in.")
    payload = verify_token(token)
    if not payload:
        raise HTTPException(status_code=401, detail="Session expired or invalid.")
    user = get_user_by_id(payload.get("sub", ""))
    if not user:
        raise HTTPException(status_code=401, detail="Account not found.")
    return {"ok": True, "user": public_user(user)}


@router.post("/signout")
async def signout(response: Response):
    _clear_session_cookie(response)
    return {"ok": True}
