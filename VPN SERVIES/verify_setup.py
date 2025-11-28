"""
VPN Service Portal - Setup Verification Script
Run this to check if everything is installed correctly
"""

import sys

def check_python_version():
    """Check Python version"""
    version = sys.version_info
    if version.major >= 3 and version.minor >= 8:
        print(f"✓ Python {version.major}.{version.minor}.{version.micro} - OK")
        return True
    else:
        print(f"✗ Python {version.major}.{version.minor}.{version.micro} - Need Python 3.8+")
        return False

def check_module(module_name, display_name=None):
    """Check if a Python module is installed"""
    if display_name is None:
        display_name = module_name
    
    try:
        __import__(module_name)
        print(f"✓ {display_name} - Installed")
        return True
    except ImportError:
        print(f"✗ {display_name} - Not installed")
        return False

def main():
    print("=" * 50)
    print("VPN Service Portal - Setup Verification")
    print("=" * 50)
    print()
    
    all_ok = True
    
    # Check Python version
    print("[1/10] Checking Python version...")
    all_ok &= check_python_version()
    print()
    
    # Check required modules
    print("[2/10] Checking FastAPI...")
    all_ok &= check_module("fastapi", "FastAPI")
    print()
    
    print("[3/10] Checking Uvicorn...")
    all_ok &= check_module("uvicorn", "Uvicorn")
    print()
    
    print("[4/10] Checking SQLAlchemy...")
    all_ok &= check_module("sqlalchemy", "SQLAlchemy")
    print()
    
    print("[5/10] Checking Pydantic...")
    all_ok &= check_module("pydantic", "Pydantic")
    print()
    
    print("[6/10] Checking bcrypt...")
    all_ok &= check_module("bcrypt", "bcrypt")
    print()
    
    print("[7/10] Checking Jinja2...")
    all_ok &= check_module("jinja2", "Jinja2")
    print()
    
    print("[8/10] Checking email-validator...")
    all_ok &= check_module("email_validator", "email-validator")
    print()
    
    print("[9/10] Checking pytest...")
    all_ok &= check_module("pytest", "pytest")
    print()
    
    print("[10/10] Checking httpx...")
    all_ok &= check_module("httpx", "httpx")
    print()
    
    # Final result
    print("=" * 50)
    if all_ok:
        print("✓ All dependencies are installed!")
        print()
        print("You can now run the application:")
        print("  python -m uvicorn app.main:app --reload")
        print()
        print("Or use the start script:")
        print("  start.bat  (Windows)")
        print("  ./start.sh (Linux/Mac)")
    else:
        print("✗ Some dependencies are missing!")
        print()
        print("Install missing dependencies with:")
        print("  pip install -r requirements.txt")
        print()
        print("Or use the start script which auto-installs:")
        print("  start.bat  (Windows)")
        print("  ./start.sh (Linux/Mac)")
    print("=" * 50)

if __name__ == "__main__":
    main()
