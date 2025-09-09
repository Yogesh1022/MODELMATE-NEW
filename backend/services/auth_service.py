# # import asyncio
# # import random
# # import logging
# # from datetime import datetime, timedelta
# # from typing import Optional
# # from fastapi import HTTPException, status, Depends, Request
# # from jose import JWTError, jwt
# # from passlib.context import CryptContext
# # from fastapi.security import OAuth2PasswordBearer
# # from pymongo.errors import DuplicateKeyError
# # from bson import ObjectId  # Add this missing import

# # from backend.services.database import get_db, get_collection
# # from backend.config import settings

# # logger = logging.getLogger(__name__)

# # class OTPRecord:
# #     def __init__(self, email: str, otp: str):
# #         self.email = email
# #         self.otp = otp
# #         self.created_at = datetime.utcnow()
# #         self.expires_at = self.created_at + timedelta(minutes=10)  # OTP valid for 10 minutes
# #         self.verified = False
# #         self.attempts = 0
# #         self.max_attempts = 3

# # async def verify_user_otp(email: str, otp: str) -> bool:
# #     """Verify user's OTP"""
# #     try:
# #         db = await get_db()
        
# #         # Find the latest unverified OTP record for this email
# #         otp_record = await db.otp_records.find_one({
# #             "email": email,
# #             "verified": False
# #         }, sort=[("created_at", -1)])
        
# #         if not otp_record:
# #             raise HTTPException(
# #                 status_code=400,
# #                 detail="No pending OTP found. Please request a new one."
# #             )
            
# #         # Check if OTP has expired
# #         if datetime.utcnow() > otp_record["expires_at"]:
# #             await db.otp_records.delete_one({"_id": otp_record["_id"]})
# #             raise HTTPException(
# #                 status_code=400,
# #                 detail="OTP has expired. Please request a new one."
# #             )
            
# #         # Verify OTP
# #         if otp_record["otp"] != otp:
# #             raise HTTPException(
# #                 status_code=400,
# #                 detail="Invalid OTP code."
# #             )
            
# #         # Mark user as verified
# #         await db.users.update_one(
# #             {"email": email},
# #             {"$set": {"verified": True}}
# #         )
        
# #         # Mark OTP as verified
# #         await db.otp_records.update_one(
# #             {"_id": otp_record["_id"]},
# #             {"$set": {"verified": True}}
# #         )
        
# #         return True
        
# #     except HTTPException:
# #         raise
# #     except Exception as e:
# #         logger.error(f"Error verifying OTP: {str(e)}")
# #         raise HTTPException(
# #             status_code=500,
# #             detail="Internal server error during OTP verification"
# #         )

# # # JWT config from environment
# # SECRET_KEY = settings.JWT_SECRET
# # ALGORITHM = "HS256"
# # ACCESS_TOKEN_EXPIRE_SECONDS = settings.JWT_EXPIRY

# # oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")
# # pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# # # Cache MongoDB collection
# # _users_collection = None

# # from pydantic import BaseModel

# # class LoginRequest(BaseModel):
# #     email: str
# #     password: str


# # async def get_users_collection():
# #     """
# #     Get or initialize the MongoDB users collection with index creation.
# #     """
# #     global _users_collection
# #     if _users_collection is None:
# #         _users_collection = await get_collection(settings.USERS_COLLECTION)
# #         try:
# #             indexes = await _users_collection.index_information()
# #             if "email_1" not in indexes:
# #                 logger.info("Creating unique index on email field")
# #                 await _users_collection.create_index([("email", 1)], unique=True, name="email_1")
# #                 logger.info("Unique index on email created successfully")
# #             else:
# #                 logger.info("Unique index on email already exists")
# #         except Exception as e:
# #             logger.error(f"Failed to create index on email: {str(e)}", exc_info=True)
# #             raise HTTPException(
# #                 status_code=500,
# #                 detail=f"Failed to initialize database indexes: {str(e)}"
# #             )
# #     return _users_collection

# # # ---------- Helper Functions ----------
# # def verify_password(plain_password, hashed_password):
# #     return pwd_context.verify(plain_password, hashed_password)

# # def get_password_hash(password):
# #     if len(password) < 8:
# #         raise ValueError("Password must be at least 8 characters")
# #     return pwd_context.hash(password)

# # def create_access_token(user_id: str):
# #     expire = datetime.utcnow() + timedelta(seconds=ACCESS_TOKEN_EXPIRE_SECONDS)
# #     to_encode = {"sub": user_id, "exp": expire}
# #     return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# # # ---------- MongoDB-based Auth ----------
# # async def create_user(name: str, email: str, password: str):
# #     logger.info(f"Creating user with email: {email}")
# #     try:
# #         collection = await get_users_collection()
# #         existing = await collection.find_one({"email": email.lower().strip()})
# #         if existing:
# #             logger.warning(f"User with email {email} already exists")
# #             return None, None

# #         user = {
# #             "name": name.strip(),
# #             "email": email.lower().strip(),
# #             "hashed_password": get_password_hash(password),
# #             "created_at": datetime.utcnow()
# #         }
        
# #         result = await collection.insert_one(user)
# #         user["_id"] = str(result.inserted_id)
# #         otp = f"{random.randint(100000, 999999)}"
# #         db = await get_db()
# #         await db[settings.OTP_COLLECTION].insert_one({
# #             "email": email.lower().strip(),
# #             "otp": otp,
# #             "created_at": datetime.utcnow()
# #         })

# #         logger.info(f"User {email} created with OTP {otp}")
# #         return user, otp

# #     except DuplicateKeyError:
# #         logger.warning(f"User with email {email} already exists")
# #         raise HTTPException(
# #             status_code=400,
# #             detail="An account with this email already exists."
# #         )
# #     except Exception as e:
# #         logger.error(f"Error creating user {email}: {str(e)}", exc_info=True)
# #         raise HTTPException(status_code=500, detail="Error creating user")

# # async def authenticate_user(email: str, password: str):
# #     logger.info(f"Authenticating user: {email}")
# #     try:
# #         collection = await get_users_collection()
# #         user = await collection.find_one({"email": email.lower().strip()})
# #         if not user or not verify_password(password, user["hashed_password"]):
# #             logger.warning(f"Authentication failed for {email}: Invalid credentials")
# #             return None
# #         user["_id"] = str(user["_id"])
# #         logger.info(f"User {email} authenticated successfully")
# #         return user
# #     except Exception as e:
# #         logger.error(f"Error authenticating user {email}: {str(e)}", exc_info=True)
# #         raise HTTPException(status_code=500, detail="Error during authentication")

# # async def get_current_user(request: Request, token: str = Depends(oauth2_scheme)):
# #     """
# #     Get the current user from JWT token in Authorization header or cookie.
# #     Prefer header, fallback to cookie.
# #     """
# #     # Prefer Authorization header, fallback to cookie
# #     header_token = token
# #     cookie_token = request.cookies.get("access_token")
# #     token_to_use = header_token or cookie_token

# #     if not token_to_use:
# #         logger.warning("No JWT token found in header or cookie")
# #         raise HTTPException(
# #             status_code=status.HTTP_401_UNAUTHORIZED,
# #             detail="Not authenticated",
# #             headers={"WWW-Authenticate": "Bearer"}
# #         )
# #     try:
# #         payload = jwt.decode(token_to_use, SECRET_KEY, algorithms=[ALGORITHM])
# #         user_id = payload.get("sub")
# #         if user_id is None:
# #             logger.warning("Invalid token: No user_id in payload")
# #             raise HTTPException(
# #                 status_code=status.HTTP_401_UNAUTHORIZED,
# #                 detail="Invalid token",
# #                 headers={"WWW-Authenticate": "Bearer"}
# #             )
# #         collection = await get_users_collection()
# #         user = await collection.find_one({"_id": ObjectId(user_id)})
# #         if not user:
# #             logger.warning(f"User not found for ID: {user_id}")
# #             raise HTTPException(
# #                 status_code=status.HTTP_401_UNAUTHORIZED,
# #                 detail="User not found",
# #                 headers={"WWW-Authenticate": "Bearer"}
# #             )
# #         user["_id"] = str(user["_id"])
# #         logger.info(f"User retrieved successfully: {user['email']}")
# #         return user
# #     except JWTError:
# #         logger.warning("Invalid or expired token")
# #         raise HTTPException(
# #             status_code=status.HTTP_401_UNAUTHORIZED,
# #             detail="Invalid token",
# #             headers={"WWW-Authenticate": "Bearer"}
# #         )
# #     except Exception as e:
# #         logger.error(f"Error retrieving user: {str(e)}", exc_info=True)
# #         raise HTTPException(
# #             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
# #             detail="Error retrieving user data"
# #         )


# import asyncio
# import random
# import logging
# from datetime import datetime, timedelta
# from typing import Optional
# from fastapi import HTTPException, status, Depends
# from jose import JWTError, jwt
# from passlib.context import CryptContext
# from pymongo.errors import DuplicateKeyError
# from bson import ObjectId

# from backend.services.database import get_db
# from backend.config import settings

# logger = logging.getLogger(__name__)

# # Constants
# pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
# ALGORITHM = settings.JWT_ALGORITHM
# ACCESS_TOKEN_EXPIRE_MINUTES = settings.JWT_EXPIRY


from datetime import datetime, timedelta
from typing import Optional, Tuple
from fastapi import HTTPException
from jose import jwt
from passlib.context import CryptContext
from pymongo.errors import DuplicateKeyError
import logging
import random

from backend.services.database import get_db
from backend.config import settings

logger = logging.getLogger(__name__)

# Initialize password context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

async def authenticate_user(email: str, password: str) -> Optional[dict]:
    """Authenticate user with email and password"""
    try:
        db = await get_db()
        
        # Find user
        user = await db.users.find_one(
            {"email": email.lower().strip()},
            projection={
                "_id": 1,
                "email": 1,
                "name": 1,
                "hashed_password": 1
            }
        )

        if not user:
            raise HTTPException(
                status_code=401,
                detail="Incorrect email or password"
            )

        # Verify password
        if not pwd_context.verify(password, user["hashed_password"]):
            logger.warning(f"Invalid password for user: {email}")
            raise HTTPException(
                status_code=401,
                detail="Incorrect email or password"
            )

        # Convert ObjectId to string
        user["_id"] = str(user["_id"])


        # Remove password hash
        user.pop("hashed_password", None)
        
        logger.info(f"User {email} authenticated successfully")
        return user

    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Authentication error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Authentication failed"
        )

def create_access_token(user_id: str) -> str:
    """Create JWT access token"""
    try:
        expire = datetime.utcnow() + timedelta(minutes=settings.JWT_EXPIRY)
        to_encode = {
            "sub": str(user_id),
            "exp": expire
        } 
        
        encoded_jwt = jwt.encode(
            to_encode,
            settings.JWT_SECRET,
            algorithm="HS256"
        )
        return encoded_jwt
        
    except Exception as e:
        logger.error(f"Token creation error: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Could not create access token"
        )

async def create_user(name: str, email: str, password: str) -> Tuple[dict, str]:
    """
    Create a new user and generate OTP
    
    Args:
        name: User's full name
        email: User's email address
        password: User's password
    
    Returns:
        Tuple[dict, str]: User document and OTP string
    """
    try:
        db = await get_db()
        
        # Check if user exists
        existing = await db.users.find_one({"email": email.lower().strip()})
        if existing:
            raise HTTPException(
                status_code=400,
                detail="Email already registered"
            )
            
        # Create user document
        user = {
            "name": name.strip(),
            "email": email.lower().strip(),
            "hashed_password": pwd_context.hash(password),
            "created_at": datetime.utcnow()
        }
        
        # Insert into database
        result = await db.users.insert_one(user)
        user["_id"] = str(result.inserted_id)
        
        # Generate OTP
        otp = ''.join(random.choices('0123456789', k=6))
        
        # Store OTP
        await db.otp_records.insert_one({
            "email": user["email"],
            "otp": otp,
            "created_at": datetime.utcnow(),
            "expires_at": datetime.utcnow() + timedelta(minutes=10)
        })
        
        # Remove sensitive data
        user.pop("hashed_password", None)
        
        logger.info(f"User created successfully: {user['email']}")
        return user, otp
        
    except DuplicateKeyError:
        logger.warning(f"Duplicate email attempt: {email}")
        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )
    except Exception as e:
        logger.error(f"Error creating user: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Could not create user account"
        )

async def verify_user_otp(email: str, otp: str) -> bool:
    """
    Verify user's OTP and mark email as verified
    
    Args:
        email: User's email address
        otp: OTP code to verify
        
    Returns:
        bool: True if verification successful
        
    Raises:
        HTTPException: If verification fails
    """
    try:
        db = await get_db()
        
        # Find the most recent OTP record
        otp_record = await db.otp_records.find_one(
            {
                "email": email.lower().strip(),
                "otp": otp,
                "expires_at": {"$gt": datetime.utcnow()}
            },
            sort=[("created_at", -1)]
        )
        
        if not otp_record:
            raise HTTPException(
                status_code=400,
                detail="Invalid or expired OTP"
            )
            
        # Mark user as verified
        result = await db.users.update_one(
            {"email": email.lower().strip()},
            {"$set": {"verified": True}}
        )
        
        if result.modified_count == 0:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )
            
        # Mark OTP as used
        await db.otp_records.update_one(
            {"_id": otp_record["_id"]},
            {"$set": {"verified": True}}
        )
        
        logger.info(f"Email verified successfully for user: {email}")
        return True
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error verifying OTP: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail="Error during verification"
        )

from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from typing import Optional
from bson import ObjectId
import logging

from backend.services.database import get_db
from backend.config import settings

# OAuth2 scheme for token authentication
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")

async def get_current_user(token: str = Depends(oauth2_scheme)) -> dict:
    """
    Get current authenticated user from JWT token
    
    Args:
        token: JWT token from request header
        
    Returns:
        dict: User document from database
        
    Raises:
        HTTPException: If token invalid or user not found
    """
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    
    try:
        # Decode JWT token
        payload = jwt.decode(
            token, 
            settings.JWT_SECRET,
            algorithms=["HS256"]
        )
        user_id: str = payload.get("sub")
        
        if user_id is None:
            raise credentials_exception
            
    except JWTError:
        raise credentials_exception
        
    try:
        # Get user from database
        db = await get_db()
        user = await db.users.find_one(
            {"_id": ObjectId(user_id)},
            projection={
                "_id": 1,
                "email": 1,
                "name": 1
            }
        )
        
        if user is None:
            raise credentials_exception
            
        # Convert ObjectId to string for JSON serialization
        user["_id"] = str(user["_id"])
        return user
        
    except Exception as e:
        logger.error(f"Error getting current user: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Error retrieving user data"
        )