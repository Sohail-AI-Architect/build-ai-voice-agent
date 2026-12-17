"""Minimal self-contained auth store (JSON file) for local/demo use.

Passwords are hashed with PBKDF2-HMAC-SHA256. No plaintext passwords stored.
"""
from __future__ import annotations

import json
import os
import secrets
import hashlib
import hmac
import base64
import time
from pathlib import Path
from typing import Any

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
USERS_FILE = DATA_DIR / "users.json"
SECRET_FILE = DATA_DIR / ".auth_secret"


def _ensure_data_dir() -> None:
    DATA_DIR.mkdir(parents=True, exist_ok=True)


def _load_users() -> dict[str, dict[str, Any]]:
    _ensure_data_dir()
    if not USERS_FILE.exists():
        return {}
    try:
        return json.loads(USERS_FILE.read_text(encoding="utf-8"))
    except Exception:
        return {}


def _save_users(users: dict[str, dict[str, Any]]) -> None:
    _ensure_data_dir()
    USERS_FILE.write_text(json.dumps(users, indent=2), encoding="utf-8")


def _get_secret() -> str:
    env = os.getenv("AUTH_SECRET", "").strip()
    if env:
        return env
    _ensure_data_dir()
    if SECRET_FILE.exists():
        return SECRET_FILE.read_text(encoding="utf-8").strip()
    secret = secrets.token_hex(32)
    SECRET_FILE.write_text(secret, encoding="utf-8")
    return secret


def hash_password(password: str) -> str:
    salt = secrets.token_hex(16)
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 200_000)
    return f"pbkdf2${salt}${dk.hex()}"


def verify_password(password: str, stored: str) -> bool:
    try:
        _, salt, expected = stored.split("$", 2)
    except ValueError:
        return False
    dk = hashlib.pbkdf2_hmac("sha256", password.encode("utf-8"), salt.encode("utf-8"), 200_000)
    return hmac.compare_digest(dk.hex(), expected)


def _b64encode(data: bytes) -> str:
    return base64.urlsafe_b64encode(data).rstrip(b"=").decode("utf-8")


def _b64decode(data: str) -> bytes:
    pad = "=" * (-len(data) % 4)
    return base64.urlsafe_b64decode(data + pad)


def create_token(user: dict[str, Any], ttl_seconds: int = 60 * 60 * 24 * 7) -> str:
    payload = {
        "sub": user["id"],
        "email": user["email"],
        "name": user["name"],
        "exp": int(time.time()) + ttl_seconds,
    }
    body = _b64encode(json.dumps(payload, separators=(",", ":")).encode("utf-8"))
    sig = hmac.new(_get_secret().encode("utf-8"), body.encode("utf-8"), hashlib.sha256).hexdigest()
    return f"{body}.{sig}"


def verify_token(token: str) -> dict[str, Any] | None:
    try:
        body, sig = token.split(".", 1)
    except ValueError:
        return None
    expected = hmac.new(_get_secret().encode("utf-8"), body.encode("utf-8"), hashlib.sha256).hexdigest()
    if not hmac.compare_digest(sig, expected):
        return None
    try:
        payload = json.loads(_b64decode(body))
    except Exception:
        return None
    if int(payload.get("exp", 0)) < int(time.time()):
        return None
    return payload


def get_user_by_email(email: str) -> dict[str, Any] | None:
    users = _load_users()
    return users.get(email.lower().strip())


def get_user_by_id(user_id: str) -> dict[str, Any] | None:
    users = _load_users()
    for user in users.values():
        if user.get("id") == user_id:
            return user
    return None


def create_user(name: str, email: str, password: str) -> dict[str, Any]:
    users = _load_users()
    key = email.lower().strip()
    if key in users:
        raise ValueError("An account with this email already exists.")
    user = {
        "id": secrets.token_hex(12),
        "name": name.strip(),
        "email": key,
        "password_hash": hash_password(password),
        "created_at": int(time.time()),
    }
    users[key] = user
    _save_users(users)
    return user


def public_user(user: dict[str, Any]) -> dict[str, Any]:
    return {"id": user["id"], "name": user["name"], "email": user["email"]}
