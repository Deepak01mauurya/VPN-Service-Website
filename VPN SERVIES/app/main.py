from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from app.api.routes import router
from app.database import init_db, get_db
from app.models import User, VPNConfig
from app.security import hash_password
import os

app = FastAPI(title="VPN Service Portal", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files
static_path = os.path.join(os.path.dirname(__file__), "static")
if not os.path.exists(static_path):
    os.makedirs(static_path)
    os.makedirs(os.path.join(static_path, "css"), exist_ok=True)

app.mount("/static", StaticFiles(directory=static_path), name="static")

# Include routes
app.include_router(router)


@app.on_event("startup")
async def startup_event():
    """Initialize database and create default data"""
    init_db()
    
    # Create default admin user if not exists
    from app.database import SessionLocal
    db = SessionLocal()
    
    try:
        admin = db.query(User).filter(User.username == "admin").first()
        if not admin:
            admin = User(
                username="admin",
                email="admin@vpnservice.com",
                password_hash=hash_password("admin123"),
                role="admin"
            )
            db.add(admin)
            db.commit()
            print("✓ Default admin user created (username: admin, password: admin123)")
        
        # Create sample VPN configs if not exist
        configs_dir = os.path.join(os.path.dirname(__file__), "configs")
        if os.path.exists(configs_dir):
            existing_configs = db.query(VPNConfig).count()
            if existing_configs == 0:
                for filename in os.listdir(configs_dir):
                    if filename.endswith((".conf", ".ovpn")):
                        file_path = os.path.join(configs_dir, filename)
                        country = filename.split("-")[0] if "-" in filename else "Unknown"
                        server_type = "WireGuard" if filename.endswith(".conf") else "OpenVPN"
                        
                        config = VPNConfig(
                            name=filename,
                            file_path=file_path,
                            country=country,
                            server_type=server_type
                        )
                        db.add(config)
                db.commit()
                print(f"✓ Loaded VPN configurations from {configs_dir}")
    
    finally:
        db.close()
    
    print("✓ VPN Service Portal started successfully!")
    print("  → Access the application at http://localhost:8000")
    print("  → Admin panel at http://localhost:8000/admin")


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
