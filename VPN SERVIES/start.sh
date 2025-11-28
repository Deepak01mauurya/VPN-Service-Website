#!/bin/bash

echo "========================================"
echo "VPN Service Website - Setup and Launch"
echo "========================================"
echo ""

echo "[1/3] Installing dependencies..."
python3 -m pip install --upgrade pip
python3 -m pip install fastapi uvicorn[standard] sqlalchemy bcrypt python-multipart jinja2 itsdangerous passlib pydantic pydantic-settings

echo ""
echo "[2/3] Starting VPN Service..."
echo ""
echo "Server will be available at: http://localhost:8000"
echo "Default admin credentials:"
echo "  Username: admin"
echo "  Password: admin123"
echo ""
echo "Press Ctrl+C to stop the server"
echo ""

cd "$(dirname "$0")"
python3 -m uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
