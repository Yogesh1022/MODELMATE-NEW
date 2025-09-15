# from fastapi import APIRouter, HTTPException, Depends, status
# from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
# from pydantic import BaseModel, EmailStr
# from typing import Optional
# from datetime import datetime, timedelta
# import jwt
# from models.user_new import User
# import logging
# import os
# from dotenv import load_dotenv

# # Load environment variables
# load_dotenv()

# # JWT settings
# SECRET_KEY = os.getenv('JWT_SECRET_KEY', 'your-secret-key')
# ALGORITHM = "HS256"
# ACCESS_TOKEN_EXPIRE_DAYS = 7

# logger = logging.getLogger(__name__)

# # Pydantic models
# class UserCreate(BaseModel):
#     username: str
#     email: EmailStr
#     password: str

# class UserLogin(BaseModel):
#     email: EmailStr
#     password: str

# class UserResponse(BaseModel):
#     id: str
#     email: EmailStr
#     username: str
#     created_at: datetime
#     last_login: Optional[datetime] = None
#     is_active: bool = True

# class Token(BaseModel):
#     access_token: str
#     token_type: str
#     user: UserResponse

# router = APIRouter()

# def create_access_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(days=ACCESS_TOKEN_EXPIRE_DAYS)
#     to_encode.update({"exp": expire})
#     encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
#     return encoded_jwt

# @router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
# async def register(user_data: UserCreate):
#     """Register a new user"""
#     try:
#         # Check if user exists
#         existing_user = await User.find_by_email(user_data.email)
#         if existing_user:
#             raise HTTPException(
#                 status_code=status.HTTP_400_BAD_REQUEST,
#                 detail="User with this email already exists"
#             )
        
#         # Create new user
#         new_user = await User.create(
#             username=user_data.username,
#             email=user_data.email,
#             password=user_data.password
#         )
        
#         # Create access token
#         access_token = create_access_token({"sub": str(new_user.id)})
        
#         return Token(
#             access_token=access_token,
#             token_type="bearer",
#             user=UserResponse(
#                 id=str(new_user.id),
#                 email=new_user.email,
#                 username=new_user.username,
#                 created_at=new_user.created_at,
#                 is_active=new_user.is_active
#             )
#         )
#     except Exception as e:
#         logger.error(f"Error during registration: {str(e)}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="Error during registration"
#         )

# @router.post("/login", response_model=Token)
# async def login(user_data: UserLogin):
#     """Login user"""
#     try:
#         # Find user by email
#         user = await User.find_by_email(user_data.email)
#         if not user:
#             raise HTTPException(
#                 status_code=status.HTTP_401_UNAUTHORIZED,
#                 detail="Invalid email or password"
#             )
        
#         # Verify password
#         if not user.verify_password(user_data.password):
#             raise HTTPException(
#                 status_code=status.HTTP_401_UNAUTHORIZED,
#                 detail="Invalid email or password"
#             )
        
#         # Update last login
#         await user.update_last_login()
        
#         # Create access token
#         access_token = create_access_token({"sub": str(user.id)})
        
#         return Token(
#             access_token=access_token,
#             token_type="bearer",
#             user=UserResponse(
#                 id=str(user.id),
#                 email=user.email,
#                 username=user.username,
#                 created_at=user.created_at,
#                 last_login=user.last_login,
#                 is_active=user.is_active
#             )
#         )
#     except HTTPException:
#         raise
#     except Exception as e:
#         logger.error(f"Error during login: {str(e)}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="Error during login"
#         )
