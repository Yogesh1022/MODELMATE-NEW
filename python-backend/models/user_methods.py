from config import get_db  # Adjust the import path as needed
from typing import Optional
from datetime import datetime

from .user import User  # Adjust the import path as needed

@classmethod
async def create(cls, username: str, email: str, password: str) -> 'User':
    """Create a new user"""
    db = await get_db()
    user = cls(username=username, email=email, password=password)
    await db.users.insert_one(user.to_dict(include_password=True))
    return user

@classmethod
async def find_by_email(cls, email: str) -> Optional['User']:
    """Find user by email"""
    db = await get_db()
    user_data = await db.users.find_one({"email": email.lower().strip()})
    if user_data:
        return cls(
            username=user_data.get("username"),
            email=user_data["email"],
            role=user_data.get("role", "user"),
            _id=user_data["_id"]
        )
    return None

async def update_last_login(self):
    """Update last login timestamp"""
    db = await get_db()
    self.last_login = datetime.utcnow()
    await db.users.update_one(
        {"_id": self._id},
        {"$set": {"last_login": self.last_login}}
    )

def verify_password(self, password: str) -> bool:
    """Verify user's password"""
    return self.verify_password(password, self.password)
