@echo off
echo ========================================
echo VPN Service Website - Setup and Launch
echo ========================================
echo.

echo [1/3] Installing dependencies...
python -m pip install --upgrade pip
python -m pip install fastapi uvicorn[standard] sqlalchemy bcrypt python-multipart jinja2 itsdangerous passlib pydantic pydantic-settings email-validator

echo.
echo [2/3] Starting VPN Service...
echo.
echo Server will be available at: http://localhost:8000
echo Default admin credentials:
echo   Username: admin
echo   Password: admin123
echo.
echo Press Ctrl+C to stop the server
echo.

cd /d "%~dp0"
python -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
