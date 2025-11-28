import bcrypt
from datetime import datetime, timedelta
from typing import Optional
import secrets


def hash_password(password: str) -> str:
    """Hash a password using bcrypt"""
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against its hash"""
    return bcrypt.checkpw(
        plain_password.encode('utf-8'),
        hashed_password.encode('utf-8')
    )


def generate_session_token() -> str:
    """Generate a secure random session token"""
    return secrets.token_urlsafe(32)


# Simple in-memory session store (for production use Redis or database)
active_sessions = {}


def create_session(user_id: int, username: str, role: str) -> str:
    """Create a new session for a user"""
    token = generate_session_token()
    active_sessions[token] = {
        "user_id": user_id,
        "username": username,
        "role": role,
        "created_at": datetime.utcnow()
    }
    return token


def get_session(token: str) -> Optional[dict]:
    """Get session data by token"""
    return active_sessions.get(token)


def delete_session(token: str) -> bool:
    """Delete a session"""
    if token in active_sessions:
        del active_sessions[token]
        return True
    return False


def cleanup_expired_sessions(max_age_hours: int = 24):
    """Remove expired sessions"""
    cutoff = datetime.utcnow() - timedelta(hours=max_age_hours)
    expired = [
        token for token, data in active_sessions.items()
        if data["created_at"] < cutoff
    ]
    for token in expired:
        del active_sessions[token]
