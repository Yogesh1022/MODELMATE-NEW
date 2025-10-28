# ModelMate - Complete Database Setup & Configuration Guide

**Project:** ModelMate - Software Development Lifecycle Dashboard  
**Database:** MongoDB  
**Version:** 1.0.0  
**Last Updated:** October 29, 2025

---

## 📋 Table of Contents

1. [Overview](#overview)
2. [Prerequisites](#prerequisites)
3. [MongoDB Installation](#mongodb-installation)
4. [Database Configuration](#database-configuration)
5. [Environment Setup](#environment-setup)
6. [Database Schema](#database-schema)
7. [Connection Setup](#connection-setup)
8. [Data Seeding](#data-seeding)
9. [Troubleshooting](#troubleshooting)
10. [Production Deployment](#production-deployment)

---

## 🎯 Overview

ModelMate uses **MongoDB** as its primary database for storing:
- User accounts and authentication data
- Project information (16 domain documents with nested projects)
- SDLC phases and diagrams
- Chat history and RAG responses
- Research papers and embeddings

### **Database Structure:**
```
MongoDB Server (localhost:27017)
└── sdlc_dashboard (Database)
    ├── users                    # User accounts
    ├── projects                 # Domain documents with nested projects
    ├── chat_history             # User chat interactions
    ├── chat_responses           # Cached RAG responses
    ├── project_embeddings       # Vector embeddings for projects
    ├── paper_embeddings         # Vector embeddings for papers
    └── research_papers          # Academic papers
```

---

## 📦 Prerequisites

### **Required Software:**

1. **MongoDB Community Server**
   - Version: 6.0+ recommended
   - Download: https://www.mongodb.com/try/download/community

2. **Python 3.9+**
   - Version: 3.11 recommended
   - Required for backend

3. **Node.js 18+**
   - Required for frontend

### **Required Python Packages:**
```bash
pymongo==4.6.0              # MongoDB driver
python-dotenv==1.0.0        # Environment variables
fastapi==0.104.1            # Web framework
bcrypt==4.1.2               # Password hashing
```

---

## 🔧 MongoDB Installation

### **Windows:**

1. **Download MongoDB:**
   ```
   https://www.mongodb.com/try/download/community
   - Select: Windows
   - Version: 6.0.x or 7.0.x
   - Package: MSI
   ```

2. **Install MongoDB:**
   - Run the `.msi` installer
   - Choose "Complete" installation
   - ✅ Check "Install MongoDB as a Service"
   - ✅ Check "Install MongoDB Compass" (GUI tool)

3. **Verify Installation:**
   ```bash
   # Check if MongoDB service is running
   sc query MongoDB
   
   # Or start MongoDB service
   net start MongoDB
   
   # Test connection
   mongosh
   # Should connect to: mongodb://localhost:27017
   ```

### **macOS:**

```bash
# Install via Homebrew
brew tap mongodb/brew
brew install mongodb-community@6.0

# Start MongoDB service
brew services start mongodb-community@6.0

# Verify installation
mongosh
```

### **Linux (Ubuntu/Debian):**

```bash
# Import MongoDB GPG key
curl -fsSL https://pgp.mongodb.com/server-6.0.asc | sudo gpg --dearmor -o /etc/apt/trusted.gpg.d/mongodb-6.gpg

# Add MongoDB repository
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu $(lsb_release -cs)/mongodb-org/6.0 multiverse" | sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list

# Update and install
sudo apt update
sudo apt install -y mongodb-org

# Start MongoDB service
sudo systemctl start mongod
sudo systemctl enable mongod

# Verify
mongosh
```

---

## ⚙️ Database Configuration

### **File Structure:**

```
python-backend/
├── config/
│   └── database.py          # MongoDB connection configuration
├── .env                      # Environment variables (create this)
└── app.py                   # Main application (database initialization)
```

### **1. Database Configuration File:**

**File:** `python-backend/config/database.py`

```python
from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
import logging
from typing import Optional

logger = logging.getLogger(__name__)

# Global database connection
client: Optional[MongoClient] = None
db = None

def init_db(mongo_uri: str):
    """Initialize MongoDB connection"""
    global client, db
    
    try:
        logger.info(f"Connecting to MongoDB: {mongo_uri}")
        client = MongoClient(mongo_uri)
        
        # Test connection
        client.admin.command('ping')
        logger.info("✅ MongoDB connection successful")
        
        # Get database name from URI
        db_name = mongo_uri.split('/')[-1] if '/' in mongo_uri else 'sdlc_dashboard'
        db = client[db_name]
        logger.info(f"✅ Database initialized: {db_name}")
        
        # Create indexes
        create_indexes()
        logger.info("✅ Database indexes created")
        
    except ConnectionFailure as e:
        logger.error(f"❌ MongoDB connection failed: {e}")
        raise e

def get_db():
    """Get database instance"""
    global db
    if db is None:
        # Auto-initialize with default URI
        init_db('mongodb://localhost:27017/sdlc_dashboard')
    return db

def create_indexes():
    """Create database indexes for better performance"""
    try:
        # Users collection
        db.users.create_index("email", unique=True)
        db.users.create_index("username", unique=True)
        
        # Projects collection
        db.projects.create_index([("name", "text"), ("description", "text")])
        db.projects.create_index("category")
        db.projects.create_index("created_at")
        
        # Nested project search indexes
        db.projects.create_index("projects.id")
        db.projects.create_index("projects.project_id")
        
        # Chat and RAG indexes
        db.chat_history.create_index("user_id")
        db.chat_history.create_index("timestamp")
        db.chat_responses.create_index("query")
        
        # Embeddings indexes
        db.project_embeddings.create_index("project_id")
        db.paper_embeddings.create_index("paper_id")
        
        logger.info("✅ Indexes created successfully")
    except Exception as e:
        logger.warning(f"⚠️ Index creation warning: {e}")

def close_db():
    """Close database connection"""
    global client
    if client:
        client.close()
        logger.info("Database connection closed")
```

---

## 🌍 Environment Setup

### **Create `.env` File:**

**Location:** `python-backend/.env`

```env
# MongoDB Configuration
MONGO_URI=mongodb://localhost:27017/sdlc_dashboard

# Alternative configurations:
# With authentication:
# MONGO_URI=mongodb://username:password@localhost:27017/sdlc_dashboard

# MongoDB Atlas (cloud):
# MONGO_URI=mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/sdlc_dashboard?retryWrites=true&w=majority

# Server Configuration
HOST=0.0.0.0
PORT=8000

# CORS Origins (frontend URLs)
CORS_ORIGINS=http://localhost:5173,http://localhost:3000,http://127.0.0.1:5173

# JWT Authentication (generate secure random strings)
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Optional: AI Features
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.2
```

### **Generate Secure SECRET_KEY:**

```python
# Run this in Python to generate a secure key
import secrets
print(secrets.token_urlsafe(32))
# Example output: xJ7k9mP2nQ8vR4wT6yU0zA1bC3dE5fG7h9iJ1kL3mN5o
```

---

## 📊 Database Schema

### **1. Users Collection:**

```javascript
{
  _id: ObjectId("..."),
  username: "john_doe",
  email: "john@example.com",
  password: "$2b$12$...",  // Bcrypt hashed
  created_at: ISODate("2025-10-29T..."),
  updated_at: ISODate("2025-10-29T...")
}
```

### **2. Projects Collection (Domain Documents):**

```javascript
{
  _id: ObjectId("673e0ca35e88f3419ec7d5c8"),
  domain: "App Development",
  metadata: {
    title: "App Development Projects Dataset",
    total_projects: 25,
    category: "Mobile Development"
  },
  projects: [  // Nested array of projects
    {
      id: "app_development-ios-001",
      project_id: "app_development-ios-001",
      name: "Fitness Tracking App",
      description: "A comprehensive fitness tracking application...",
      category: "App",
      subcategory: "mobile",
      difficulty: "Intermediate",
      estimated_duration: "8-10 weeks",
      tags: ["React Native", "Firebase", "HealthKit"],
      technologies: ["React Native", "Firebase", "Redux"],
      features: ["User authentication", "Activity tracking", ...],
      sdlc: {
        requirements: "...",
        design: "...",
        implementation: "...",
        testing: "...",
        deployment: "..."
      },
      diagrams: {
        class: "@startuml ... @enduml",
        sequence: "@startuml ... @enduml",
        usecase: "@startuml ... @enduml",
        er: "@startuml ... @enduml",
        flowchart: "@startuml ... @enduml",
        workflow: "@startuml ... @enduml"
      },
      created_at: ISODate("2025-10-20T..."),
      updated_at: ISODate("2025-10-29T...")
    },
    // ... more projects (up to 25 per domain)
  ]
}
```

### **3. Chat History Collection:**

```javascript
{
  _id: ObjectId("..."),
  user_id: ObjectId("..."),
  message: "How do I implement authentication?",
  response: "To implement authentication...",
  timestamp: ISODate("2025-10-29T..."),
  tokens_used: 150
}
```

---

## 🔌 Connection Setup

### **1. Application Startup:**

**File:** `python-backend/app.py`

```python
from fastapi import FastAPI
from config.database import init_db
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup: Initialize database
    try:
        mongo_uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017/sdlc_dashboard')
        init_db(mongo_uri)
        logger.info("✅ Database connected successfully")
    except Exception as e:
        logger.error(f"❌ Database connection failed: {e}")
        raise
    yield
    # Shutdown
    logger.info("Shutting down...")

app = FastAPI(lifespan=lifespan)
```

### **2. Using Database in API Routes:**

```python
from config.database import get_db

@router.get("/projects")
async def list_projects():
    db = get_db()
    
    # Query all domain documents
    domains = list(db.projects.find())
    
    # Extract nested projects
    all_projects = []
    for domain in domains:
        if 'projects' in domain:
            all_projects.extend(domain['projects'])
    
    return {"projects": all_projects, "count": len(all_projects)}

@router.get("/projects/{project_id}")
async def get_project(project_id: str):
    db = get_db()
    
    # Search for nested project
    domain_doc = db.projects.find_one({
        "$or": [
            {"projects.id": project_id},
            {"projects.project_id": project_id}
        ]
    })
    
    if domain_doc and 'projects' in domain_doc:
        for project in domain_doc['projects']:
            if project.get('id') == project_id or project.get('project_id') == project_id:
                return project
    
    raise HTTPException(status_code=404, detail="Project not found")
```

---

## 🌱 Data Seeding

### **Option 1: Load from JSON Dataset Files**

**Location:** `data/iot_projects_dataset.json`

```python
from config.database import get_db
import json
from pathlib import Path

def seed_projects_from_json():
    """Load projects from JSON dataset files"""
    db = get_db()
    data_dir = Path(__file__).parent.parent / "data"
    
    # Check if already seeded
    if db.projects.count_documents({}) > 0:
        print("⚠️ Database already contains projects. Skipping seed.")
        return
    
    dataset_files = [
        "iot_projects_dataset.json",
        # Add more dataset files as they become available
    ]
    
    for filename in dataset_files:
        filepath = data_dir / filename
        if not filepath.exists():
            print(f"⚠️ File not found: {filename}")
            continue
        
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Insert as domain document
        domain_doc = {
            "domain": data['metadata']['domain'],
            "metadata": data['metadata'],
            "projects": data['projects']
        }
        
        db.projects.insert_one(domain_doc)
        print(f"✅ Loaded {len(data['projects'])} projects from {filename}")

# Run seeding
if __name__ == "__main__":
    seed_projects_from_json()
```

### **Option 2: MongoDB Compass (GUI)**

1. **Open MongoDB Compass**
2. **Connect:** `mongodb://localhost:27017`
3. **Create Database:** `sdlc_dashboard`
4. **Import JSON:**
   - Click "ADD DATA" → "Import JSON or CSV"
   - Select your JSON file
   - Import as collection: `projects`

---

## 🐛 Troubleshooting

### **Issue 1: MongoDB Connection Refused**

**Error:** `ConnectionFailure: [Errno 111] Connection refused`

**Solutions:**
```bash
# Check if MongoDB is running
# Windows:
sc query MongoDB
net start MongoDB

# macOS:
brew services list
brew services start mongodb-community@6.0

# Linux:
sudo systemctl status mongod
sudo systemctl start mongod
```

### **Issue 2: Database Not Found**

**Error:** `Database sdlc_dashboard not found`

**Solution:** MongoDB creates databases on first write operation. Just insert data and it will be created automatically.

### **Issue 3: Authentication Failed**

**Error:** `Authentication failed`

**Solution:** If you enabled MongoDB authentication, update `.env`:
```env
MONGO_URI=mongodb://username:password@localhost:27017/sdlc_dashboard?authSource=admin
```

### **Issue 4: Nested Project Not Found**

**Error:** `Project app_development-ios-001 not found in database`

**Solution:** Ensure MongoDB queries use dot notation for nested arrays:
```python
db.projects.find_one({"projects.id": "app_development-ios-001"})
```

### **Issue 5: Index Creation Failed**

**Error:** `Index creation warning: ...`

**Solution:** This is usually a warning, not an error. Indexes may already exist. To rebuild:
```javascript
// In MongoDB Shell
use sdlc_dashboard
db.projects.dropIndexes()
// Then restart your Python app to recreate indexes
```

---

## 🚀 Production Deployment

### **MongoDB Atlas (Cloud):**

1. **Create Account:** https://www.mongodb.com/cloud/atlas
2. **Create Cluster** (Free tier available)
3. **Get Connection String:**
   ```
   mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/sdlc_dashboard?retryWrites=true&w=majority
   ```
4. **Update `.env`:**
   ```env
   MONGO_URI=mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/sdlc_dashboard?retryWrites=true&w=majority
   ```

### **Security Best Practices:**

1. **Enable Authentication:**
   ```bash
   # MongoDB config file: /etc/mongod.conf
   security:
     authorization: enabled
   ```

2. **Use Environment Variables:**
   - Never commit `.env` to Git
   - Add `.env` to `.gitignore`

3. **Strong Passwords:**
   - Use 32+ character random passwords
   - Rotate credentials regularly

4. **Network Security:**
   - Use MongoDB Atlas IP whitelist
   - Enable SSL/TLS connections
   - Use VPN for remote access

5. **Backups:**
   ```bash
   # Backup
   mongodump --uri="mongodb://localhost:27017/sdlc_dashboard" --out=/backup/

   # Restore
   mongorestore --uri="mongodb://localhost:27017" /backup/sdlc_dashboard/
   ```

---

## 📊 Database Indexes (Performance)

### **Current Indexes:**

```javascript
// Users
db.users.createIndex({email: 1}, {unique: true})
db.users.createIndex({username: 1}, {unique: true})

// Projects (for text search)
db.projects.createIndex({name: "text", description: "text"})
db.projects.createIndex({category: 1})
db.projects.createIndex({created_at: -1})

// Nested project search (IMPORTANT!)
db.projects.createIndex({"projects.id": 1})
db.projects.createIndex({"projects.project_id": 1})

// Chat history
db.chat_history.createIndex({user_id: 1})
db.chat_history.createIndex({timestamp: -1})

// Embeddings
db.project_embeddings.createIndex({project_id: 1})
db.paper_embeddings.createIndex({paper_id: 1})
```

---

## 📝 Quick Reference

### **Start MongoDB:**
```bash
# Windows: net start MongoDB
# macOS: brew services start mongodb-community@6.0
# Linux: sudo systemctl start mongod
```

### **Connect with MongoDB Shell:**
```bash
mongosh mongodb://localhost:27017/sdlc_dashboard
```

### **Check Database Status:**
```javascript
// In MongoDB Shell
show dbs
use sdlc_dashboard
db.stats()
show collections
db.projects.countDocuments()
```

### **Backend Server:**
```bash
cd python-backend
uvicorn app:app --reload --host 0.0.0.0 --port 8000
```

### **Test Connection:**
```bash
curl http://localhost:8000/api/projects/raw
```

---

## ✅ Verification Checklist

- [ ] MongoDB installed and running
- [ ] Database `sdlc_dashboard` created (auto-created on first write)
- [ ] `.env` file created with `MONGO_URI`
- [ ] Python dependencies installed (`pip install -r requirements.txt`)
- [ ] Backend starts without database errors
- [ ] Can access `http://localhost:8000/docs` (FastAPI Swagger UI)
- [ ] Test endpoint returns data: `GET /api/projects/raw`
- [ ] Frontend connects to backend successfully
- [ ] Can create user accounts (authentication works)
- [ ] Can view and select projects
- [ ] Diagram generation works

---

## 📞 Support & Resources

- **MongoDB Documentation:** https://docs.mongodb.com/
- **FastAPI Documentation:** https://fastapi.tiangolo.com/
- **PyMongo Documentation:** https://pymongo.readthedocs.io/
- **MongoDB Compass:** https://www.mongodb.com/products/compass

---

**Database Setup Complete! 🎉**

Your ModelMate application is now configured with MongoDB and ready for development!
