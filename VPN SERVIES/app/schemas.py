from pydantic import BaseModel, EmailStr, Field, field_validator
from typing import Optional
from datetime import datetime


class UserBase(BaseModel):
    """Base user schema"""
    username: str = Field(..., min_length=3, max_length=50)
    email: EmailStr


class UserCreate(UserBase):
    """Schema for user registration"""
    password: str = Field(..., min_length=6, max_length=100)

    @field_validator('password')
    @classmethod
    def password_strength(cls, v):
        if len(v) < 6:
            raise ValueError('Password must be at least 6 characters long')
        return v


class UserLogin(BaseModel):
    """Schema for user login"""
    username: str
    password: str


class UserResponse(UserBase):
    """Schema for user response"""
    id: int
    role: str
    created_at: datetime

    class Config:
        from_attributes = True


class VPNConfigBase(BaseModel):
    """Base VPN config schema"""
    name: str
    country: str
    server_type: str = "WireGuard"


class VPNConfigCreate(VPNConfigBase):
    """Schema for creating VPN config"""
    file_path: str


class VPNConfigResponse(VPNConfigBase):
    """Schema for VPN config response"""
    id: int
    file_path: str
    created_at: datetime

    class Config:
        from_attributes = True


class SessionBase(BaseModel):
    """Base session schema"""
    server: str
    bytes_sent: float = 0.0
    bytes_recv: float = 0.0
    duration_seconds: int = 0


class SessionCreate(SessionBase):
    """Schema for creating session"""
    user_id: int


class SessionResponse(SessionBase):
    """Schema for session response"""
    id: int
    user_id: int
    timestamp: datetime

    class Config:
        from_attributes = True


class LogCreate(BaseModel):
    """Schema for creating log"""
    action: str
    user_id: Optional[int] = None
    details: Optional[str] = None


class LogResponse(BaseModel):
    """Schema for log response"""
    id: int
    action: str
    user_id: Optional[int]
    timestamp: datetime
    details: Optional[str]

    class Config:
        from_attributes = True


class DashboardStats(BaseModel):
    """Dashboard statistics"""
    total_sessions: int
    total_bytes_sent: float
    total_bytes_recv: float
    active_servers: int
    recent_sessions: list
