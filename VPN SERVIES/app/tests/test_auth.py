"""
Unit tests for authentication functionality
"""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.models import Base, User
from app.database import get_db
from app.security import hash_password

# Test database setup
TEST_DATABASE_URL = "sqlite:///./test_vpn.db"
engine = create_engine(TEST_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def override_get_db():
    """Override database dependency for testing"""
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db
client = TestClient(app)


@pytest.fixture(scope="function")
def test_db():
    """Create fresh test database for each test"""
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)


def test_signup_success(test_db):
    """Test successful user registration"""
    response = client.post(
        "/signup",
        data={
            "username": "testuser",
            "email": "test@example.com",
            "password": "password123"
        },
        follow_redirects=False
    )
    
    assert response.status_code == 303  # Redirect to login
    assert response.headers["location"] == "/login"


def test_signup_duplicate_username(test_db):
    """Test signup with duplicate username"""
    # First signup
    client.post(
        "/signup",
        data={
            "username": "testuser",
            "email": "test1@example.com",
            "password": "password123"
        }
    )
    
    # Second signup with same username
    response = client.post(
        "/signup",
        data={
            "username": "testuser",
            "email": "test2@example.com",
            "password": "password123"
        }
    )
    
    assert response.status_code == 200
    assert b"Username or email already exists" in response.content


def test_login_success(test_db):
    """Test successful login"""
    # Create user
    db = TestingSessionLocal()
    user = User(
        username="testuser",
        email="test@example.com",
        password_hash=hash_password("password123"),
        role="user"
    )
    db.add(user)
    db.commit()
    db.close()
    
    # Login
    response = client.post(
        "/login",
        data={
            "username": "testuser",
            "password": "password123"
        },
        follow_redirects=False
    )
    
    assert response.status_code == 303  # Redirect to dashboard
    assert response.headers["location"] == "/dashboard"
    assert "session_token" in response.cookies


def test_login_invalid_credentials(test_db):
    """Test login with invalid credentials"""
    response = client.post(
        "/login",
        data={
            "username": "nonexistent",
            "password": "wrongpass"
        }
    )
    
    assert response.status_code == 200
    assert b"Invalid username or password" in response.content


def test_logout(test_db):
    """Test logout functionality"""
    response = client.get("/logout", follow_redirects=False)
    
    assert response.status_code == 303  # Redirect to home
    assert response.headers["location"] == "/"


def test_dashboard_requires_auth(test_db):
    """Test that dashboard requires authentication"""
    response = client.get("/dashboard", follow_redirects=False)
    
    # Should redirect to login or raise authentication error
    assert response.status_code in [303, 307, 401]


def test_password_hashing():
    """Test password hashing and verification"""
    from app.security import hash_password, verify_password
    
    password = "testpassword123"
    hashed = hash_password(password)
    
    # Hash should be different from original
    assert hashed != password
    
    # Verification should work
    assert verify_password(password, hashed) is True
    
    # Wrong password should fail
    assert verify_password("wrongpassword", hashed) is False


def test_session_token_generation():
    """Test session token generation"""
    from app.security import generate_session_token
    
    token1 = generate_session_token()
    token2 = generate_session_token()
    
    # Tokens should be unique
    assert token1 != token2
    
    # Tokens should have reasonable length
    assert len(token1) > 20
    assert len(token2) > 20
