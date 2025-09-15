# Secure Token Generation System Documentation

## Overview

This document explains the comprehensive secure token generation logic implemented for user authentication during login, signup, and logout operations. The system uses manual JWT implementation with enhanced security features.

## Architecture

### Backend Security Stack
- **FastAPI** with HTTPBearer authentication
- **JWT (JSON Web Tokens)** with JOSE library
- **PBKDF2** password hashing with salt
- **Session tracking** and management
- **Token refresh** mechanism
- **Automatic expiration** handling

### Frontend Security Features
- **Automatic token refresh** before expiration
- **Secure token storage** with validation
- **React Context** for auth state management
- **Protected routes** with role/permission checks
- **Session monitoring** and cleanup

## Token Security Features

### 1. Enhanced JWT Payload
```json
{
  "sub": "user_id",           // Subject (user ID)
  "email": "user@example.com", // User email
  "role": "user",             // User role
  "permissions": [],          // User permissions array
  "exp": 1234567890,          // Expiration timestamp
  "iat": 1234567890,          // Issued at timestamp
  "type": "access",           // Token type (access/refresh)
  "jti": "unique-token-id"    // JWT ID for tracking
}
```

### 2. Token Types
- **Access Token**: Short-lived (24 hours) for API access
- **Refresh Token**: Long-lived (30 days) for token renewal
- **Password Reset Token**: Very short-lived (1 hour) for password resets

### 3. Security Measures
- **Secure random secrets** using `secrets.token_urlsafe()`
- **Token blacklisting** capability (session invalidation)
- **IP address tracking** for session monitoring
- **User agent fingerprinting** for device identification
- **Concurrent session limits** (max 5 sessions per user)

## Implementation Details

### Backend Components

#### 1. Token Manager Class (`utils/auth.py`)
```python
class TokenManager:
    @staticmethod
    def create_access_token(data: Dict[str, Any]) -> str:
        # Creates secure access token with enhanced payload
    
    @staticmethod
    def create_refresh_token(user_id: str) -> str:
        # Creates long-lived refresh token
    
    @staticmethod
    def verify_token(token: str, token_type: str) -> Dict[str, Any]:
        # Verifies and decodes JWT with type checking
    
    @staticmethod
    def create_token_response(user_id: str, user_data: Dict) -> Dict:
        # Creates complete auth response with both tokens
```

#### 2. Security Utils Class
```python
class SecurityUtils:
    @staticmethod
    def hash_password(password: str) -> str:
        # PBKDF2 with salt and 100,000 iterations
    
    @staticmethod
    def verify_password(password: str, hashed: str) -> bool:
        # Secure password verification
    
    @staticmethod
    def generate_session_id() -> str:
        # Cryptographically secure session IDs
```

#### 3. Auth API Endpoints (`api/auth_secure.py`)
- `POST /api/auth/register` - User registration with validation
- `POST /api/auth/login` - Secure login with session tracking  
- `POST /api/auth/refresh` - Token refresh endpoint
- `POST /api/auth/logout` - Single device logout
- `POST /api/auth/logout-all` - All devices logout
- `GET /api/auth/me` - Current user information
- `GET /api/auth/sessions` - Active sessions list

### Frontend Components

#### 1. Token Manager (`lib/authSecure.js`)
```javascript
class TokenManager {
  static setToken(token, refreshToken, expiresIn)
  static getToken()
  static clearTokens()
  static scheduleTokenRefresh(expiresIn)
  static isTokenExpired()
}
```

#### 2. Auth Service
```javascript
class AuthService {
  static async login(email, password)
  static async register(userData)
  static async refreshAccessToken()
  static async logout(logoutAllDevices)
  static async authenticatedRequest(url, options)
}
```

#### 3. Auth Context (`contexts/AuthContext.jsx`)
- React Context for global auth state
- Automatic token refresh handling
- Protected route components
- Role-based access control

## Security Flow

### 1. Registration Flow
```
1. User submits registration form
2. Frontend validates password complexity
3. Backend validates input and checks duplicates
4. Password hashed with PBKDF2 + salt
5. User created in database
6. JWT tokens generated (access + refresh)
7. Session tracked with IP/UserAgent
8. Tokens returned to frontend
9. Automatic token refresh scheduled
```

### 2. Login Flow
```
1. User submits credentials
2. Backend finds user by email
3. Password verified against hash
4. Last login timestamp updated
5. JWT tokens generated with user data
6. Session tracking initiated
7. Tokens stored securely in frontend
8. Auth context updated
9. User redirected to dashboard
```

### 3. Token Refresh Flow
```
1. Access token expires (or 5 min before)
2. Frontend automatically calls refresh endpoint
3. Backend validates refresh token
4. New access token generated
5. Updated tokens stored
6. API requests continue seamlessly
```

### 4. Logout Flow
```
1. User initiates logout
2. Backend invalidates sessions
3. Frontend clears all tokens
4. Auth context reset
5. User redirected to login
6. Optional: logout from all devices
```

## Password Security

### Requirements
- Minimum 8 characters
- At least one uppercase letter
- At least one lowercase letter  
- At least one digit
- At least one special character
- Maximum length limits to prevent DoS

### Hashing
```python
# PBKDF2 with SHA-256, 100,000 iterations
salt = secrets.token_hex(16)
pwd_hash = hashlib.pbkdf2_hmac('sha256', password.encode(), salt.encode(), 100000)
stored_hash = f"{salt}:{pwd_hash.hex()}"
```

## Session Management

### Session Tracking
```python
session_data = {
    "session_id": SecurityUtils.generate_session_id(),
    "ip_address": request.client.host,
    "user_agent": request.headers.get("user-agent", ""),
    "login_time": datetime.utcnow(),
    "last_activity": datetime.utcnow()
}
```

### Concurrent Sessions
- Maximum 5 active sessions per user
- Oldest sessions automatically invalidated
- Session cleanup on logout
- Device identification for security

## Frontend Token Storage

### Current Implementation
```javascript
// localStorage (consider httpOnly cookies for production)
localStorage.setItem('auth_token', accessToken);
localStorage.setItem('refresh_token', refreshToken);
localStorage.setItem('token_expiry', expiryTimestamp);
```

### Production Recommendations
- **httpOnly cookies** for tokens
- **Secure + SameSite** cookie flags
- **CSRF protection** tokens
- **Content Security Policy** headers

## Security Best Practices

### Token Security
✅ Short expiration times (24h access, 30d refresh)  
✅ Secure random generation  
✅ JWT ID tracking for blacklisting  
✅ Token type validation  
✅ Automatic refresh handling  

### Password Security
✅ Strong complexity requirements  
✅ PBKDF2 with high iteration count  
✅ Unique salt per password  
✅ Secure comparison functions  

### Session Security
✅ IP address tracking  
✅ User agent fingerprinting  
✅ Session timeout handling  
✅ Concurrent session limits  
✅ Secure session invalidation  

### API Security
✅ HTTPS enforcement  
✅ Rate limiting (recommended)  
✅ Input validation  
✅ Error message sanitization  
✅ CORS configuration  

## Environment Configuration

### Required Environment Variables
```env
JWT_SECRET_KEY=your-super-secret-key-at-least-32-chars
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=1440  # 24 hours
JWT_REFRESH_TOKEN_EXPIRE_DAYS=30      # 30 days
DATABASE_URL=mongodb://localhost:27017/yourdb
```

### Production Security
- Use strong, random JWT secrets
- Enable HTTPS/TLS everywhere
- Implement rate limiting
- Add request logging
- Monitor failed login attempts
- Set up alerting for suspicious activity

## Testing the Implementation

### Backend Testing
```bash
# Test registration
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@example.com","password":"SecurePass123!","confirm_password":"SecurePass123!"}'

# Test login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"test@example.com","password":"SecurePass123!"}'

# Test token refresh
curl -X POST http://localhost:8000/api/auth/refresh \
  -H "Content-Type: application/json" \
  -d '{"refresh_token":"your_refresh_token_here"}'
```

### Frontend Testing
```javascript
// Browser console testing
AuthService.login('test@example.com', 'SecurePass123!')
  .then(data => console.log('Login success:', data))
  .catch(err => console.error('Login failed:', err));

// Test automatic refresh
TokenManager.scheduleTokenRefresh(3600); // 1 hour

// Test protected request
AuthService.authenticatedRequest('/api/projects/')
  .then(response => response.json())
  .then(data => console.log('Protected data:', data));
```

## Migration from Basic Auth

### Steps to Upgrade
1. Install new auth dependencies
2. Update backend routes to use new auth API
3. Replace frontend auth calls
4. Wrap app with AuthProvider
5. Update protected components
6. Test all auth flows
7. Monitor for issues

### Backward Compatibility
The new system maintains API compatibility while adding enhanced security features. Existing tokens will need to be regenerated with the new system.

This secure token generation system provides enterprise-level authentication security with automatic token management, comprehensive session tracking, and robust protection against common security vulnerabilities.
