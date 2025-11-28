"""
Usage Simulator - Generate fake VPN session data for testing
"""
import random
from datetime import datetime, timedelta
from sqlalchemy.orm import Session
from app.models import Session as VPNSession


SERVERS = [
    "US-NewYork-WG-01",
    "UK-London-WG-02",
    "DE-Berlin-WG-03",
    "JP-Tokyo-WG-04",
    "AU-Sydney-WG-05",
    "CA-Toronto-WG-06",
    "FR-Paris-WG-07",
    "SG-Singapore-WG-08"
]


def generate_fake_sessions(db: Session, user_id: int, count: int = 10) -> int:
    """
    Generate fake VPN sessions for a user
    
    Args:
        db: Database session
        user_id: User ID to generate sessions for
        count: Number of sessions to generate
    
    Returns:
        Number of sessions created
    """
    sessions_created = 0
    
    for i in range(count):
        # Random server selection
        server = random.choice(SERVERS)
        
        # Random data transfer (in bytes)
        # Simulate realistic usage: 10MB to 500MB sent, 50MB to 2GB received
        bytes_sent = random.uniform(10 * 1024 * 1024, 500 * 1024 * 1024)
        bytes_recv = random.uniform(50 * 1024 * 1024, 2 * 1024 * 1024 * 1024)
        
        # Random duration: 60 seconds to 2 hours
        duration_seconds = random.randint(60, 7200)
        
        # Random timestamp within last 30 days
        days_ago = random.randint(0, 30)
        hours_ago = random.randint(0, 23)
        timestamp = datetime.utcnow() - timedelta(days=days_ago, hours=hours_ago)
        
        # Create session
        session = VPNSession(
            user_id=user_id,
            server=server,
            bytes_sent=bytes_sent,
            bytes_recv=bytes_recv,
            duration_seconds=duration_seconds,
            timestamp=timestamp
        )
        
        db.add(session)
        sessions_created += 1
    
    db.commit()
    
    return sessions_created


def generate_sessions_for_all_users(db: Session, sessions_per_user: int = 5) -> dict:
    """
    Generate fake sessions for all users in the database
    
    Args:
        db: Database session
        sessions_per_user: Number of sessions to generate per user
    
    Returns:
        Dictionary with user_id -> sessions_count mapping
    """
    from app.models import User
    
    users = db.query(User).all()
    result = {}
    
    for user in users:
        count = generate_fake_sessions(db, user.id, sessions_per_user)
        result[user.id] = count
    
    return result


if __name__ == "__main__":
    # For standalone testing
    from app.database import SessionLocal
    
    db = SessionLocal()
    try:
        # Generate sessions for user ID 1
        count = generate_fake_sessions(db, user_id=1, count=15)
        print(f"✓ Generated {count} fake sessions for user 1")
    finally:
        db.close()
