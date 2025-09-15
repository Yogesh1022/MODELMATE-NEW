#!/usr/bin/env python3
"""
Setup script for secure authentication system
Configures environment variables and validates dependencies
"""

import os
import secrets
import sys
from pathlib import Path

def generate_jwt_secret():
    """Generate a secure JWT secret key"""
    return secrets.token_urlsafe(32)

def create_env_file():
    """Create or update .env file with secure defaults"""
    env_path = Path('.env')
    
    # Generate secure JWT secret
    jwt_secret = generate_jwt_secret()
    
    env_content = f"""# Secure Authentication Configuration
# Generated on {__import__('datetime').datetime.now().isoformat()}

# JWT Configuration
JWT_SECRET_KEY={jwt_secret}
JWT_ACCESS_TOKEN_EXPIRE_MINUTES=1440
JWT_REFRESH_TOKEN_EXPIRE_DAYS=30

# Database Configuration
DATABASE_URL=mongodb://localhost:27017/modelmate
DATABASE_NAME=modelmate

# Security Settings
BCRYPT_ROUNDS=12
SESSION_TIMEOUT_MINUTES=60
MAX_CONCURRENT_SESSIONS=5

# CORS Settings (adjust for production)
CORS_ORIGINS=["http://localhost:3000", "http://localhost:5173"]

# Rate Limiting (requests per minute)
RATE_LIMIT_LOGIN=5
RATE_LIMIT_REGISTER=3
RATE_LIMIT_API=100

# Email Configuration (for password reset)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USERNAME=your-email@gmail.com
SMTP_PASSWORD=your-app-password
EMAIL_FROM=your-email@gmail.com

# Production Security (set to true in production)
HTTPS_ONLY=false
SECURE_COOKIES=false
CSRF_PROTECTION=false
"""

    if env_path.exists():
        print("⚠️  .env file already exists. Creating backup...")
        backup_path = Path('.env.backup')
        env_path.rename(backup_path)
        print(f"   Backup saved as {backup_path}")
    
    with open(env_path, 'w') as f:
        f.write(env_content)
    
    print(f"✅ Created .env file with secure JWT secret")
    print(f"   Secret: {jwt_secret[:16]}...")
    
    return jwt_secret

def check_dependencies():
    """Check if required Python packages are installed"""
    required_packages = [
        'fastapi',
        'python-jose[cryptography]',
        'passlib[bcrypt]',
        'python-multipart',
        'python-dotenv',
        'pymongo',
        'motor',
        'uvicorn',
        'pydantic[email]'
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            __import__(package.split('[')[0].replace('-', '_'))
        except ImportError:
            missing_packages.append(package)
    
    if missing_packages:
        print("❌ Missing required packages:")
        for package in missing_packages:
            print(f"   - {package}")
        print("\n📦 Install missing packages with:")
        print(f"   pip install {' '.join(missing_packages)}")
        return False
    
    print("✅ All required packages are installed")
    return True

def create_requirements_file():
    """Create requirements.txt for the secure auth system"""
    requirements = """# Secure Authentication System Requirements
fastapi==0.104.1
python-jose[cryptography]==3.3.0
passlib[bcrypt]==1.7.4
python-multipart==0.0.6
python-dotenv==1.0.0
pymongo==4.6.0
motor==3.3.2
uvicorn[standard]==0.24.0
pydantic[email]==2.5.0
bcrypt==4.1.2
cryptography==41.0.8

# Optional: for enhanced security
slowapi==0.1.9  # Rate limiting
redis==5.0.1    # Session storage (production)
"""
    
    with open('requirements.txt', 'w') as f:
        f.write(requirements)
    
    print("✅ Created requirements.txt")

def setup_frontend_auth():
    """Create setup instructions for frontend"""
    instructions = """
# Frontend Setup Instructions

## 1. Install Dependencies
```bash
npm install @tanstack/react-query axios js-cookie
```

## 2. Wrap your App with AuthProvider
```jsx
import { AuthProvider } from './contexts/AuthContext';

function App() {
  return (
    <AuthProvider>
      <Router>
        {/* Your app components */}
      </Router>
    </AuthProvider>
  );
}
```

## 3. Use the Auth Hook
```jsx
import { useAuth } from './contexts/AuthContext';

function Dashboard() {
  const { user, logout, isAuthenticated } = useAuth();
  
  if (!isAuthenticated) {
    return <div>Please log in</div>;
  }
  
  return (
    <div>
      <h1>Welcome, {user.username}!</h1>
      <button onClick={() => logout()}>Logout</button>
    </div>
  );
}
```

## 4. Protect Routes
```jsx
import { ProtectedRoute } from './contexts/AuthContext';

<ProtectedRoute requiredRole="admin">
  <AdminPanel />
</ProtectedRoute>
```
"""
    
    with open('FRONTEND_SETUP.md', 'w') as f:
        f.write(instructions)
    
    print("✅ Created FRONTEND_SETUP.md")

def create_test_script():
    """Create a test script for the auth system"""
    test_script = """#!/usr/bin/env python3
\"\"\"
Test script for secure authentication system
\"\"\"

import asyncio
import aiohttp
import json

BASE_URL = "http://localhost:8000"

async def test_auth_flow():
    \"\"\"Test the complete authentication flow\"\"\"
    async with aiohttp.ClientSession() as session:
        
        # Test registration
        print("🧪 Testing registration...")
        register_data = {
            "username": "testuser",
            "email": "test@example.com",
            "password": "SecurePass123!",
            "confirm_password": "SecurePass123!"
        }
        
        async with session.post(f"{BASE_URL}/api/auth/register", 
                               json=register_data) as resp:
            if resp.status == 201:
                data = await resp.json()
                access_token = data["access_token"]
                print("✅ Registration successful")
                print(f"   Token: {access_token[:20]}...")
            else:
                error = await resp.text()
                print(f"❌ Registration failed: {error}")
                return
        
        # Test login
        print("\\n🧪 Testing login...")
        login_data = {
            "email": "test@example.com",
            "password": "SecurePass123!"
        }
        
        async with session.post(f"{BASE_URL}/api/auth/login",
                               json=login_data) as resp:
            if resp.status == 200:
                data = await resp.json()
                access_token = data["access_token"]
                refresh_token = data["refresh_token"]
                print("✅ Login successful")
                print(f"   Access Token: {access_token[:20]}...")
                print(f"   Refresh Token: {refresh_token[:20]}...")
            else:
                error = await resp.text()
                print(f"❌ Login failed: {error}")
                return
        
        # Test protected endpoint
        print("\\n🧪 Testing protected endpoint...")
        headers = {"Authorization": f"Bearer {access_token}"}
        
        async with session.get(f"{BASE_URL}/api/auth/me",
                              headers=headers) as resp:
            if resp.status == 200:
                data = await resp.json()
                print("✅ Protected endpoint access successful")
                print(f"   User: {data['username']} ({data['email']})")
            else:
                error = await resp.text()
                print(f"❌ Protected endpoint failed: {error}")
        
        # Test token refresh
        print("\\n🧪 Testing token refresh...")
        refresh_data = {"refresh_token": refresh_token}
        
        async with session.post(f"{BASE_URL}/api/auth/refresh",
                               json=refresh_data) as resp:
            if resp.status == 200:
                data = await resp.json()
                new_access_token = data["access_token"]
                print("✅ Token refresh successful")
                print(f"   New Token: {new_access_token[:20]}...")
            else:
                error = await resp.text()
                print(f"❌ Token refresh failed: {error}")
        
        # Test logout
        print("\\n🧪 Testing logout...")
        headers = {"Authorization": f"Bearer {access_token}"}
        
        async with session.post(f"{BASE_URL}/api/auth/logout",
                               headers=headers) as resp:
            if resp.status == 200:
                print("✅ Logout successful")
            else:
                error = await resp.text()
                print(f"❌ Logout failed: {error}")

if __name__ == "__main__":
    print("🚀 Starting authentication system tests...")
    print("📝 Make sure the server is running on http://localhost:8000")
    print()
    
    try:
        asyncio.run(test_auth_flow())
        print("\\n🎉 All tests completed!")
    except Exception as e:
        print(f"\\n💥 Test failed: {e}")
"""
    
    with open('test_auth.py', 'w') as f:
        f.write(test_script)
    
    # Make it executable
    os.chmod('test_auth.py', 0o755)
    print("✅ Created test_auth.py")

def main():
    """Main setup function"""
    print("🔐 Setting up Secure Authentication System")
    print("=" * 50)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8 or higher is required")
        sys.exit(1)
    
    print("✅ Python version check passed")
    
    # Create .env file
    jwt_secret = create_env_file()
    
    # Check dependencies
    if not check_dependencies():
        print("\\n📋 Next steps:")
        print("1. Install missing packages")
        print("2. Run this setup script again")
        sys.exit(1)
    
    # Create additional files
    create_requirements_file()
    setup_frontend_auth()
    create_test_script()
    
    print("\\n🎉 Setup completed successfully!")
    print("\\n📋 Next steps:")
    print("1. Start MongoDB server")
    print("2. Run the backend server: uvicorn main:app --reload")
    print("3. Test the authentication: python test_auth.py")
    print("4. Set up frontend using FRONTEND_SETUP.md")
    print("\\n🔒 Security notes:")
    print(f"- Your JWT secret: {jwt_secret[:16]}... (keep this secure!)")
    print("- Update .env for production deployment")
    print("- Enable HTTPS in production")
    print("- Consider using httpOnly cookies for tokens")

if __name__ == "__main__":
    main()
