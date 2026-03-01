import os
import sys

# add parent dir to path to import app items
sys.path.append(os.path.dirname(os.path.dirname(__file__)))

from app.core.database import SessionLocal
from app.models.user import User
from app.core.security import get_password_hash

def init_db():
    db = SessionLocal()
    user = db.query(User).filter(User.email == "admin@apple.com").first()
    if not user:
        admin_user = User(
            email="admin@apple.com",
            hashed_password=get_password_hash("admin123"),
            is_superuser=True,
            is_active=True
        )
        db.add(admin_user)
        db.commit()
        db.refresh(admin_user)
        print("Created default admin user: admin@apple.com / admin123")
    else:
        print("Admin user already exists.")
    db.close()

if __name__ == "__main__":
    init_db()
