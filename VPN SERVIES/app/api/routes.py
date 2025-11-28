from fastapi import APIRouter, Depends, HTTPException, status, Request, Response, Form
from fastapi.responses import HTMLResponse, RedirectResponse, FileResponse
from fastapi.templating import Jinja2Templates
from sqlalchemy.orm import Session
from sqlalchemy import func, desc
from app.database import get_db
from app.models import User, VPNConfig, Session as VPNSession, Log
from app.schemas import UserCreate, UserLogin, SessionCreate, LogCreate
from app.security import (
    hash_password, verify_password, create_session, 
    get_session, delete_session
)
from typing import Optional
import os

router = APIRouter()
templates = Jinja2Templates(directory="app/templates")


def get_current_user(request: Request) -> Optional[dict]:
    """Get current user from session cookie"""
    session_token = request.cookies.get("session_token")
    if session_token:
        return get_session(session_token)
    return None


def require_auth(request: Request):
    """Require authentication - redirect to login if not authenticated"""
    user = get_current_user(request)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_303_SEE_OTHER,
            headers={"Location": "/login"}
        )
    return user


def require_admin(request: Request):
    """Require admin role"""
    user = require_auth(request)
    if user.get("role") != "admin":
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Admin access required"
        )
    return user


@router.get("/", response_class=HTMLResponse)
async def index(request: Request):
    """Landing page"""
    user = get_current_user(request)
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "user": user}
    )


@router.get("/signup", response_class=HTMLResponse)
async def signup_page(request: Request):
    """Signup page"""
    user = get_current_user(request)
    if user:
        return RedirectResponse(url="/dashboard", status_code=303)
    return templates.TemplateResponse(
        "signup.html",
        {"request": request, "error": None}
    )


@router.post("/signup")
async def signup(
    request: Request,
    username: str = Form(...),
    email: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    """Handle user registration"""
    # Check if user already exists
    existing_user = db.query(User).filter(
        (User.username == username) | (User.email == email)
    ).first()
    
    if existing_user:
        return templates.TemplateResponse(
            "signup.html",
            {"request": request, "error": "Username or email already exists"}
        )
    
    # Create new user
    hashed_pwd = hash_password(password)
    new_user = User(
        username=username,
        email=email,
        password_hash=hashed_pwd,
        role="user"
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    
    # Log the action
    log = Log(action=f"User {username} registered", user_id=new_user.id)
    db.add(log)
    db.commit()
    
    return RedirectResponse(url="/login", status_code=303)


@router.get("/login", response_class=HTMLResponse)
async def login_page(request: Request):
    """Login page"""
    user = get_current_user(request)
    if user:
        return RedirectResponse(url="/dashboard", status_code=303)
    return templates.TemplateResponse(
        "login.html",
        {"request": request, "error": None}
    )


@router.post("/login")
async def login(
    request: Request,
    response: Response,
    username: str = Form(...),
    password: str = Form(...),
    db: Session = Depends(get_db)
):
    """Handle user login"""
    user = db.query(User).filter(User.username == username).first()
    
    if not user or not verify_password(password, user.password_hash):
        return templates.TemplateResponse(
            "login.html",
            {"request": request, "error": "Invalid username or password"}
        )
    
    # Create session
    session_token = create_session(user.id, user.username, user.role)
    
    # Log the action
    log = Log(action=f"User {username} logged in", user_id=user.id)
    db.add(log)
    db.commit()
    
    # Set cookie and redirect
    redirect = RedirectResponse(url="/dashboard", status_code=303)
    redirect.set_cookie(
        key="session_token",
        value=session_token,
        httponly=True,
        max_age=86400  # 24 hours
    )
    return redirect


@router.get("/logout")
async def logout(request: Request, response: Response):
    """Handle user logout"""
    session_token = request.cookies.get("session_token")
    if session_token:
        delete_session(session_token)
    
    redirect = RedirectResponse(url="/", status_code=303)
    redirect.delete_cookie("session_token")
    return redirect


@router.get("/dashboard", response_class=HTMLResponse)
async def dashboard(request: Request, db: Session = Depends(get_db)):
    """User dashboard"""
    user = require_auth(request)
    
    # Get VPN configs
    vpn_configs = db.query(VPNConfig).all()
    
    # Get user sessions
    sessions = db.query(VPNSession).filter(
        VPNSession.user_id == user["user_id"]
    ).order_by(desc(VPNSession.timestamp)).limit(10).all()
    
    # Calculate stats
    total_sent = db.query(func.sum(VPNSession.bytes_sent)).filter(
        VPNSession.user_id == user["user_id"]
    ).scalar() or 0
    
    total_recv = db.query(func.sum(VPNSession.bytes_recv)).filter(
        VPNSession.user_id == user["user_id"]
    ).scalar() or 0
    
    total_sessions = db.query(func.count(VPNSession.id)).filter(
        VPNSession.user_id == user["user_id"]
    ).scalar() or 0
    
    # Get server distribution
    server_stats = db.query(
        VPNSession.server,
        func.count(VPNSession.id).label('count')
    ).filter(
        VPNSession.user_id == user["user_id"]
    ).group_by(VPNSession.server).all()
    
    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "user": user,
            "vpn_configs": vpn_configs,
            "sessions": sessions,
            "total_sent": total_sent,
            "total_recv": total_recv,
            "total_sessions": total_sessions,
            "server_stats": server_stats
        }
    )


@router.get("/download/{config_id}")
async def download_config(
    request: Request,
    config_id: int,
    db: Session = Depends(get_db)
):
    """Download VPN configuration file"""
    user = require_auth(request)
    
    config = db.query(VPNConfig).filter(VPNConfig.id == config_id).first()
    if not config:
        raise HTTPException(status_code=404, detail="Config not found")
    
    if not os.path.exists(config.file_path):
        raise HTTPException(status_code=404, detail="Config file not found")
    
    # Log the download
    log = Log(
        action=f"User {user['username']} downloaded {config.name}",
        user_id=user["user_id"]
    )
    db.add(log)
    db.commit()
    
    return FileResponse(
        path=config.file_path,
        filename=config.name,
        media_type="application/octet-stream"
    )


@router.get("/admin", response_class=HTMLResponse)
async def admin_panel(request: Request, db: Session = Depends(get_db)):
    """Admin panel"""
    user = require_admin(request)
    
    # Get all users
    users = db.query(User).all()
    
    # Get all configs
    configs = db.query(VPNConfig).all()
    
    # Get recent logs
    logs = db.query(Log).order_by(desc(Log.timestamp)).limit(50).all()
    
    # Get all sessions
    all_sessions = db.query(VPNSession).order_by(desc(VPNSession.timestamp)).limit(50).all()
    
    return templates.TemplateResponse(
        "admin.html",
        {
            "request": request,
            "user": user,
            "users": users,
            "configs": configs,
            "logs": logs,
            "sessions": all_sessions
        }
    )


@router.post("/simulate")
async def simulate_usage(request: Request, db: Session = Depends(get_db)):
    """Trigger usage simulator"""
    user = require_auth(request)
    
    # Import and run simulator
    from app.scripts.usage_simulator import generate_fake_sessions
    
    count = generate_fake_sessions(db, user["user_id"])
    
    # Log the action
    log = Log(
        action=f"User {user['username']} generated {count} fake sessions",
        user_id=user["user_id"]
    )
    db.add(log)
    db.commit()
    
    return RedirectResponse(url="/dashboard", status_code=303)
