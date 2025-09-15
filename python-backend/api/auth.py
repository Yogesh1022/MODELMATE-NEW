# from fastapi import APIRouter, HTTPException, Depends, status
# from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
# from pydantic import BaseModel, EmailStr
# from typing import Optional
# from datetime import datetime, timedelta
# import jwt
# from models.user import User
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
#     role: str = "user"
#     created_at: datetime
#     last_login: Optional[datetime] = None
#     is_active: bool = True

# class Token(BaseModel):
#     access_token: str
#     token_type: str
#     user: UserResponse

# def create_access_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(days=ACCESS_TOKEN_EXPIRE_DAYS)
#     to_encode.update({"exp": expire})
#     encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
#     return encoded_jwt
# #         if not user:
# #             raise HTTPException(
# #                 status_code=status.HTTP_401_UNAUTHORIZED,
# #                 detail="Invalid email or password"
# #             )
        
# #         # Verify password
# #         if not user.verify_password(user_data.password):
# #             raise HTTPException(
# #                 status_code=status.HTTP_401_UNAUTHORIZED,
# #                 detail="Invalid email or password"
# #             )
        
# #         # Update last login
# #         user.update_last_login()
        
# #         # Create access token
# #         access_token = create_access_token({"sub": str(user.id)})
        
# #         return Token(
# #             access_token=access_token,
# #             token_type="bearer",
# #             user=UserResponse(
# #                 id=str(user.id),
# #                 email=user.email,
# #                 username=user.username,
# #                 created_at=user.created_at,
# #                 last_login=user.last_login,
# #                 is_active=user.is_active
# #             )
# #         )
# #     except HTTPException:
# #         raise
# #     except Exception as e:
# #         logger.error(f"Error during login: {str(e)}")
# #         raise HTTPException(
# #             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
# #             detail="Error during login"
# #         )

# # #     """Verify if token is valid"""
# # #     try:
# # #         user = User.find_by_id(current_user)
# # #         if not user:
# # #             raise HTTPException(
# # #                 status_code=status.HTTP_401_UNAUTHORIZED,
# # #                 detail="Invalid token"
# # #             )
        
# # #         return {
# # #             "message": "Token is valid",
# # #             "user_id": current_user
# # #         }
        
# # #     except Exception as e:
# # #         logger.error(f"Token verification error: {e}")
# # #         raise HTTPException(
# # #             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
# # #             detail="Failed to verify token"
# # #         )
# # from fastapi import APIRouter, HTTPException, Depends, status
# # from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
# # from pydantic import BaseModel, EmailStr
# # from typing import Optional
# # from datetime import datetime
# # from models.user import User
# # from utils.auth import create_access_token, get_current_user
# # import logging

# # logger = logging.getLogger(__name__)

# # # Pydantic models
# # class UserCreate(BaseModel):
# #     email: EmailStr
# #     password: str

# # class UserResponse(BaseModel):
# #     id: str
# #     email: EmailStr
# #     username: str
# #     role: str
# #     created_at: datetime
# #     last_login: Optional[datetime] = None
# #     is_active: bool = True

# # class Token(BaseModel):
# #     access_token: str
# #     token_type: str
# #     user: UserResponse

# # # Create FastAPI router (not Flask blueprint)
# # auth_router = APIRouter()

# # @auth_router.post("/signup", response_model=Token, status_code=status.HTTP_201_CREATED)
# # async def register(user_data: UserCreate):
# #     """Register a new user"""
# #     try:
# #         # Check if user exists
# #         existing_user = User.find_by_email(user_data.email)
# #         if existing_user:
# #             raise HTTPException(
# #                 status_code=status.HTTP_400_BAD_REQUEST,
# #                 detail="User with this email already exists"
# #             )
        
# #         # Generate username from email (part before @)
# #         username = user_data.email.split('@')[0]
        
# #         # Create new user
# #         new_user = User.create(
# #             username=username,
# #             email=user_data.email,
# #             password=user_data.password
# #         )
        
# #         # Create access token
# #         access_token = create_access_token({"sub": str(new_user.id)})
        
# #         return Token(
# #             access_token=access_token,
# #             token_type="bearer",
# #             user=UserResponse(
# #                 id=str(new_user.id),
# #                 email=new_user.email,
# #                 username=new_user.username,
# #                 created_at=new_user.created_at,
# #                 is_active=new_user.is_active
# #             )
# #         )
# #     except Exception as e:
# #         logger.error(f"Error during registration: {str(e)}")
# #         raise HTTPException(
# #             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
# #             detail="Error during registration"
# #         )

# # @router.post("/login", response_model=Token)
# # def login(user_data: UserLogin):
# #     """Login user"""
# #     try:
# #         # Find user by email
# #         user = User.find_by_email(user_data.email)
# #         if not user:
# #             raise HTTPException(
# #                 status_code=status.HTTP_401_UNAUTHORIZED,
# #                 detail="Invalid email or password"
# #             )
        
# #         # Verify password
# #         if not user.verify_password(user_data.password):
# #             raise HTTPException(
# #                 status_code=status.HTTP_401_UNAUTHORIZED,
# #                 detail="Invalid email or password"
# #             )
        
# #         # Update last login
# #         user.update_last_login()
        
# #         # Create access token
# #         access_token = create_access_token({"sub": str(user.id)})
        
# #         return Token(
# #             access_token=access_token,
# #             token_type="bearer",
# #             user=UserResponse(
# #                 id=str(user.id),
# #                 email=user.email,
# #                 username=user.username,
# #                 created_at=user.created_at,
# #                 last_login=user.last_login,
# #                 is_active=user.is_active
# #             )
# #         )
# #     except HTTPException:
# #         raise
# #     except Exception as e:
# #         logger.error(f"Error during login: {str(e)}")
# #         raise HTTPException(
# #             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
# #             detail="Error during login"
# #         )
        
# #         # Create new user
# #         user = User(email=user_data.email, password=user_data.password)
# #         user.save()
        
# #         # Generate access token
# #         access_token = create_access_token({"sub": str(user._id)})
        
# #         return {
# #             "access_token": access_token,
# #             "token_type": "bearer",
# #             "user": {
# #                 "id": str(user._id),
# #                 "email": user.email,
# #                 "role": user.role,
# #                 "created_at": user.created_at,
# #                 "is_active": user.is_active
# #             }
# #         }
        
# #     except HTTPException:
# #         raise
# #     except Exception as e:
# #         logger.error(f"Registration error: {e}")
# #         raise HTTPException(
# #             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
# #             detail="Failed to register user"
# #         )

# # @auth_router.post("/login", response_model=Token)
# # async def login(form_data: OAuth2PasswordRequestForm = Depends()):
# #     """Login user"""
# #     try:
# #         # Find user
# #         user = User.find_by_email(form_data.username)  # username field contains email
# #         if not user or not User.verify_password(form_data.password, user.password):
# #             raise HTTPException(
# #                 status_code=status.HTTP_401_UNAUTHORIZED,
# #                 detail="Invalid email or password",
# #                 headers={"WWW-Authenticate": "Bearer"},
# #             )
        
# #         # Update last login
# #         user.update_last_login()
        
# #         # Generate access token
# #         access_token = create_access_token({"sub": str(user._id)})
        
# #         return {
# #             "access_token": access_token,
# #             "token_type": "bearer",
# #             "user": {
# #                 "id": str(user._id),
# #                 "email": user.email,
# #                 "username": user.username,
# #                 "role": user.role,
# #                 "created_at": user.created_at,
# #                 "last_login": user.last_login,
# #                 "is_active": user.is_active
# #             }
# #         }
        
# #     except HTTPException:
# #         raise
# #     except Exception as e:
# #         logger.error(f"Login error: {e}")
# #         raise HTTPException(
# #             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
# #             detail="Failed to login"
# #         )

# # @auth_router.post("/logout")
# # async def logout(current_user: str = Depends(get_current_user)):
# #     """Logout user (client-side token removal)"""
# #     return {"message": "Logout successful"}

# # @auth_router.get("/me", response_model=UserResponse)
# # async def get_me(current_user: str = Depends(get_current_user)):
# #     """Get current user information"""
# #     try:
# #         user = User.find_by_id(current_user)
# #         if not user:
# #             raise HTTPException(
# #                 status_code=status.HTTP_404_NOT_FOUND,
# #                 detail="User not found"
# #             )
        
# #         return {
# #             "id": str(user._id),
# #             "email": user.email,
# #             "username": user.username,
# #             "role": user.role,
# #             "created_at": user.created_at,
# #             "last_login": user.last_login,
# #             "is_active": user.is_active
# #         }
        
# #     except HTTPException:
# #         raise
# #     except Exception as e:
# #         logger.error(f"Get user error: {e}")
# #         raise HTTPException(
# #             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
# #             detail="Failed to get user information"
# #         )

# # @auth_router.get("/verify")
# # async def verify_token(current_user: str = Depends(get_current_user)):
# #     """Verify if token is valid"""
# #     try:
# #         user = User.find_by_id(current_user)
# #         if not user:
# #             raise HTTPException(
# #                 status_code=status.HTTP_401_UNAUTHORIZED,
# #                 detail="Invalid token"
# #             )
        
# #         return {
# #             "message": "Token is valid",
# #             "user_id": current_user
# #         }
        
# #     except HTTPException:
# #         raise
# #     except Exception as e:
# #         logger.error(f"Token verification error: {e}")
# #         raise HTTPException(
# #             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
# #             detail="Failed to verify token"
# #         )

# from fastapi import APIRouter, HTTPException, Depends, status
# from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
# from pydantic import BaseModel, EmailStr
# from typing import Optional
# from datetime import datetime, timedelta
# from jose import JWTError, jwt
# from models.user import User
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

# # OAuth2 scheme
# oauth2_scheme = OAuth2PasswordBearer(tokenUrl="api/auth/login")

# # Pydantic models
# class UserCreate(BaseModel):
#     email: EmailStr
#     password: str

# class UserLogin(BaseModel):
#     email: EmailStr
#     password: str

# class UserResponse(BaseModel):
#     id: str
#     email: EmailStr
#     username: str
#     role: str
#     created_at: datetime
#     last_login: Optional[datetime] = None
#     is_active: bool = True

# class Token(BaseModel):
#     access_token: str
#     token_type: str
#     user: UserResponse

# def create_access_token(data: dict):
#     to_encode = data.copy()
#     expire = datetime.utcnow() + timedelta(days=ACCESS_TOKEN_EXPIRE_DAYS)
#     to_encode.update({"exp": expire})
#     encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
#     return encoded_jwt

# async def get_current_user(token: str = Depends(oauth2_scheme)):
#     credentials_exception = HTTPException(
#         status_code=status.HTTP_401_UNAUTHORIZED,
#         detail="Could not validate credentials",
#         headers={"WWW-Authenticate": "Bearer"},
#     )
#     try:
#         payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
#         user_id: str = payload.get("sub")
#         if user_id is None:
#             raise credentials_exception
#         return user_id
#     except JWTError:
#         raise credentials_exception

# # Create FastAPI router
# auth_router = APIRouter()

# @auth_router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
# async def register(user_data: UserCreate):
#     """Register a new user"""
#     try:
#         # Check if user exists
#         existing_user = User.find_by_email(user_data.email)
#         if existing_user:
#             raise HTTPException(
#                 status_code=status.HTTP_400_BAD_REQUEST,
#                 detail="User with this email already exists"
#             )
        
#         # Create new user with username
#         user = User(email=user_data.email, password=user_data.password)
#         user.username = user_data.username
#         user.save()
        
#         # Create access token
#         access_token = create_access_token({"sub": str(user._id)})
        
#         return Token(
#             access_token=access_token,
#             token_type="bearer",
#             user=UserResponse(
#                 id=str(user._id),
#                 email=user.email,
#                 username=user.username,
#                 role=user.role,
#                 created_at=user.created_at,
#                 is_active=user.is_active
#             )
#         )
#     except HTTPException:
#         raise
#     except Exception as e:
#         logger.error(f"Error during registration: {str(e)}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail=f"Error during registration: {str(e)}"
#         )

# @auth_router.post("/login", response_model=Token)
# async def login(user_data: UserLogin):
#     """Login user with JSON data"""
#     try:
#         # Find user by email
#         user = User.find_by_email(user_data.email)
#         if not user:
#             raise HTTPException(
#                 status_code=status.HTTP_401_UNAUTHORIZED,
#                 detail="Invalid email or password",
#                 headers={"WWW-Authenticate": "Bearer"},
#             )
        
#         # Verify password
#         if not User.verify_password(user_data.password, user.password):
#             raise HTTPException(
#                 status_code=status.HTTP_401_UNAUTHORIZED,
#                 detail="Invalid email or password",
#                 headers={"WWW-Authenticate": "Bearer"},
#             )
        
#         # Update last login
#         user.update_last_login()
        
#         # Create access token
#         access_token = create_access_token({"sub": str(user._id)})
        
#         # Get username or create from email
#         username = getattr(user, 'username', user.email.split('@')[0])
        
#         return Token(
#             access_token=access_token,
#             token_type="bearer",
#             user=UserResponse(
#                 id=str(user._id),
#                 email=user.email,
#                 username=username,
#                 role=user.role,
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
#             detail=f"Error during login: {str(e)}"
#         )

# @auth_router.post("/logout")
# async def logout(current_user: str = Depends(get_current_user)):
#     """Logout user (client-side token removal)"""
#     return {"message": "Logout successful"}

# @auth_router.get("/me", response_model=UserResponse)
# async def get_me(current_user: str = Depends(get_current_user)):
#     """Get current user information"""
#     try:
#         user = User.find_by_id(current_user)
#         if not user:
#             raise HTTPException(
#                 status_code=status.HTTP_404_NOT_FOUND,
#                 detail="User not found"
#             )
        
#         # Get username or create from email
#         username = getattr(user, 'username', user.email.split('@')[0])
        
#         return UserResponse(
#             id=str(user._id),
#             email=user.email,
#             username=username,
#             role=user.role,
#             created_at=user.created_at,
#             last_login=user.last_login,
#             is_active=user.is_active
#         )
        
#     except HTTPException:
#         raise
#     except Exception as e:
#         logger.error(f"Get user error: {e}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="Failed to get user information"
#         )

# @auth_router.get("/verify")
# async def verify_token(current_user: str = Depends(get_current_user)):
#     """Verify if token is valid"""
#     try:
#         user = User.find_by_id(current_user)
#         if not user:
#             raise HTTPException(
#                 status_code=status.HTTP_401_UNAUTHORIZED,
#                 detail="Invalid token"
#             )
        
#         return {
#             "message": "Token is valid",
#             "user_id": current_user
#         }
        
#     except HTTPException:
#         raise
#     except Exception as e:
#         logger.error(f"Token verification error: {e}")
#         raise HTTPException(
#             status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
#             detail="Failed to verify token"
#         )

from fastapi import APIRouter, HTTPException, Depends, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime, timedelta
import jwt
from models.user import User
import logging
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# JWT settings
SECRET_KEY = os.getenv('JWT_SECRET_KEY')
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_DAYS = 7

logger = logging.getLogger(__name__)

# Pydantic models
class UserCreate(BaseModel):
    username: str
    email: EmailStr
    password: str

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class UserResponse(BaseModel):
    id: str
    email: EmailStr
    username: str
    role: str = "user"
    created_at: datetime
    last_login: Optional[datetime] = None
    is_active: bool = True

class Token(BaseModel):
    access_token: str
    token_type: str
    user: UserResponse

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(days=ACCESS_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire})
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

# HTTPBearer for token authentication
security = HTTPBearer()

async def get_current_user(credentials: HTTPAuthorizationCredentials = Depends(security)):
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )
    try:
        token = credentials.credentials
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        user_id: str = payload.get("sub")
        if user_id is None:
            raise credentials_exception
        return user_id
    except jwt.JWTError:
        raise credentials_exception

# Create FastAPI router
auth_router = APIRouter()

@auth_router.post("/register", response_model=Token, status_code=status.HTTP_201_CREATED)
async def register(user_data: UserCreate):
    """Register a new user"""
    try:
        # Check if user exists
        existing_user = User.find_by_email(user_data.email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="User with this email already exists"
            )
        
        # Create new user with username
        user = User(email=user_data.email, password=user_data.password)
        user.username = user_data.username
        user.save()
        
        # Create access token
        access_token = create_access_token({"sub": str(user._id)})
        
        return Token(
            access_token=access_token,
            token_type="bearer",
            user=UserResponse(
                id=str(user._id),
                email=user.email,
                username=user.username,
                role=user.role,
                created_at=user.created_at,
                is_active=user.is_active
            )
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error during registration: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error during registration: {str(e)}"
        )

@auth_router.post("/login", response_model=Token)
async def login(user_data: UserLogin):
    """Login user with JSON data"""
    try:
        # Find user by email
        user = User.find_by_email(user_data.email)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Verify password
        if not User.verify_password(user_data.password, user.password):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password",
                headers={"WWW-Authenticate": "Bearer"},
            )
        
        # Update last login
        user.update_last_login()
        
        # Create access token
        access_token = create_access_token({"sub": str(user._id)})
        
        # Get username or create from email
        username = getattr(user, 'username', user.email.split('@')[0])
        
        return Token(
            access_token=access_token,
            token_type="bearer",
            user=UserResponse(
                id=str(user._id),
                email=user.email,
                username=username,
                role=user.role,
                created_at=user.created_at,
                last_login=user.last_login,
                is_active=user.is_active
            )
        )
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Error during login: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail=f"Error during login: {str(e)}"
        )

@auth_router.post("/logout")
async def logout(current_user: str = Depends(get_current_user)):
    """Logout user (client-side token removal)"""
    return {"message": "Logout successful"}

@auth_router.get("/me", response_model=UserResponse)
async def get_me(current_user: str = Depends(get_current_user)):
    """Get current user information"""
    try:
        user = User.find_by_id(current_user)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="User not found"
            )
        
        # Get username or create from email
        username = getattr(user, 'username', user.email.split('@')[0])
        
        return UserResponse(
            id=str(user._id),
            email=user.email,
            username=username,
            role=user.role,
            created_at=user.created_at,
            last_login=user.last_login,
            is_active=user.is_active
        )
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Get user error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to get user information"
        )

@auth_router.get("/verify")
async def verify_token(current_user: str = Depends(get_current_user)):
    """Verify if token is valid"""
    try:
        user = User.find_by_id(current_user)
        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid token"
            )
        
        return {
            "message": "Token is valid",
            "user_id": current_user
        }
        
    except HTTPException:
        raise
    except Exception as e:
        logger.error(f"Token verification error: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to verify token"
        )
