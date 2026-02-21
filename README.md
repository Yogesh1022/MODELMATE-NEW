# ModelMate - AI-Powered Project Management & Research Analysis Platform

<div align="center">

![Version](https://img.shields.io/badge/version-1.0.0-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Python](https://img.shields.io/badge/python-3.9+-blue.svg)
![Node](https://img.shields.io/badge/node-18+-green.svg)
![MongoDB](https://img.shields.io/badge/mongodb-6.0+-brightgreen.svg)

**Enterprise-grade full-stack application for managing software projects with AI-powered diagram generation, research paper analysis, and comprehensive SDLC tracking.**

[Features](#-features) • [Quick Start](#-quick-start) • [Documentation](#-documentation) • [Architecture](#-architecture) • [API Reference](#-api-reference)

</div>

---

## 📑 Table of Contents

- [Overview](#-overview)
- [Features](#-features)
- [Technology Stack](#-technology-stack)
- [Prerequisites](#-prerequisites)
- [Quick Start](#-quick-start)
- [Installation](#-installation)
  - [Windows](#windows)
  - [macOS](#macos)
  - [Linux](#linux)
- [Configuration](#-configuration)
- [Usage](#-usage)
- [API Documentation](#-api-documentation)
- [Project Structure](#-project-structure)
- [Development](#-development)
- [Testing](#-testing)
- [Deployment](#-deployment)
- [Troubleshooting](#-troubleshooting)
- [Contributing](#-contributing)
- [License](#-license)

---

## 🎯 Overview

**ModelMate** is a comprehensive project management platform that combines traditional project tracking with cutting-edge AI capabilities. It addresses key challenges in software development:

- **Automated Documentation**: Generate UML diagrams (Class, Sequence, Use Case) automatically
- **Research Analysis**: Analyze and compare academic papers with AI-powered insights
- **Centralized Management**: Single platform for requirements, design, and SDLC tracking
- **Team Collaboration**: Share diagrams, templates, and project knowledge seamlessly
- **Educational Support**: Interactive learning tools for UML, SDLC, and software design

Built with modern technologies and industry best practices, ModelMate scales from individual developers to enterprise teams.

---

## ✨ Features

### Core Capabilities

- 🔐 **Secure Authentication**: JWT-based authentication with bcrypt password hashing
- 📊 **Project Management**: Complete CRUD operations for projects and tasks
- 🤖 **AI-Powered Generation**: Create projects and diagrams from natural language
- 📈 **Visual Analytics**: Interactive dashboards with Chart.js visualizations
- 🎨 **UML Diagram Generation**: Automated Class, Sequence, and Use Case diagrams
- 📱 **Responsive UI**: Modern React interface with Radix UI components
- 🌙 **Dark Mode**: System-aware theme with manual toggle

### Paperly - Research Analysis Module

- 📄 **PDF Analysis**: Upload and analyze research papers automatically
- 🔍 **ArXiv Integration**: Search and download papers directly from ArXiv
- 📊 **Comparison Tool**: Side-by-side paper comparison with AI insights
- 📚 **Library Management**: Organize and track analyzed papers
- 🧠 **NLP Processing**: Extract key concepts, methodologies, and findings
- 💡 **Recommendations**: AI-driven suggestions for research directions

---

## 🛠 Technology Stack

### Frontend
- **Framework**: React 18.2+ with Vite 5.x
- **UI Library**: Radix UI Components + Tailwind CSS 4.x
- **State Management**: React Context API
- **HTTP Client**: Axios 1.11+
- **Charts**: Chart.js 4.5+
- **Routing**: React Router DOM 6.x
- **Animations**: Framer Motion 12.x

### Backend
- **Framework**: FastAPI 0.104+
- **Runtime**: Uvicorn (ASGI server)
- **Database**: MongoDB 6.0+ (PyMongo 4.6+)
- **Authentication**: JWT (python-jose) + bcrypt
- **Validation**: Pydantic 2.5+
- **Diagrams**: PlantUML + Graphviz
- **AI/ML**: NumPy, scikit-learn, NLTK
- **PDF Processing**: PyPDF2, pdfplumber

### Infrastructure
- **Database**: MongoDB (Local or Atlas)
- **Version Control**: Git
- **Package Managers**: npm (frontend), pip (backend)
- **Environment**: python-dotenv for configuration

---

## 📋 Prerequisites

### Required Software

| Software | Version | Purpose | Download Link |
|----------|---------|---------|---------------|
| **Python** | 3.9+ | Backend runtime | [python.org](https://www.python.org/downloads/) |
| **Node.js** | 18+ | Frontend runtime | [nodejs.org](https://nodejs.org/) |
| **MongoDB** | 6.0+ | Database | [mongodb.com](https://www.mongodb.com/try/download/community) |
| **Git** | 2.x+ | Version control | [git-scm.com](https://git-scm.com/) |

### Optional Tools

| Software | Purpose |
|----------|---------|
| **MongoDB Compass** | GUI for database management |
| **Postman/Insomnia** | API testing |
| **VS Code** | Recommended IDE |
| **Docker** | Containerized deployment |

### System Requirements

- **OS**: Windows 10+, macOS 10.15+, or Linux (Ubuntu 20.04+)
- **RAM**: 4GB minimum, 8GB recommended
- **Storage**: 2GB free space
- **Network**: Internet connection for package downloads

---

## 🚀 Quick Start

Get up and running in under 5 minutes:

```bash
# Clone repository
git clone <your-repository-url>
cd complete_project

# Start MongoDB (Windows)
net start MongoDB

# Install backend dependencies
cd python-backend
pip install -r requirements.txt

# Start backend server
uvicorn app:app --reload --port 8000

# In a new terminal, install frontend dependencies
cd frontend
npm install

# Start frontend development server
npm run dev
```

**Access URLs:**
- Frontend: http://localhost:5173
- Backend API: http://localhost:8000
- API Docs: http://localhost:8000/docs

---

## 💿 Installation

### Windows

#### 1. Install MongoDB

```powershell
# Download from https://www.mongodb.com/try/download/community
# Or use Chocolatey
choco install mongodb

# Start MongoDB service
net start MongoDB

# Verify installation
mongosh --version
```

#### 2. Clone and Setup Backend

```powershell
# Clone repository
git clone <your-repository-url>
cd complete_project\python-backend

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
Copy-Item .env.example .env
# Edit .env with your settings
```

#### 3. Setup Frontend

```powershell
cd ..\frontend

# Install dependencies
npm install

# Optional: Verify installation
npm list
```

#### 4. Start Services

```powershell
# Option 1: Use batch script (starts both)
cd ..
.\start_servers.bat

# Option 2: Manual start
# Terminal 1 - Backend
cd python-backend
.\venv\Scripts\Activate
uvicorn app:app --reload --port 8000

# Terminal 2 - Frontend
cd frontend
npm run dev
```

---

### macOS

#### 1. Install MongoDB

```bash
# Install Homebrew (if not installed)
/bin/bash -c "$(curl -fsSL https://raw.githubusercontent.com/Homebrew/install/HEAD/install.sh)"

# Install MongoDB
brew tap mongodb/brew
brew install mongodb-community@6.0

# Start MongoDB
brew services start mongodb-community@6.0

# Verify installation
mongosh --version
```

#### 2. Clone and Setup Backend

```bash
# Clone repository
git clone <your-repository-url>
cd complete_project/python-backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env with your settings (use nano or vim)
```

#### 3. Setup Frontend

```bash
cd ../frontend

# Install dependencies
npm install
```

#### 4. Start Services

```bash
# Terminal 1 - Backend
cd python-backend
source venv/bin/activate
uvicorn app:app --reload --port 8000

# Terminal 2 - Frontend
cd frontend
npm run dev
```

---

### Linux (Ubuntu/Debian)

#### 1. Install MongoDB

```bash
# Import MongoDB GPG key
curl -fsSL https://pgp.mongodb.com/server-6.0.asc | \
  sudo gpg --dearmor -o /etc/apt/trusted.gpg.d/mongodb-6.gpg

# Add MongoDB repository
echo "deb [ arch=amd64,arm64 ] https://repo.mongodb.org/apt/ubuntu $(lsb_release -cs)/mongodb-org/6.0 multiverse" | \
  sudo tee /etc/apt/sources.list.d/mongodb-org-6.0.list

# Install MongoDB
sudo apt update
sudo apt install -y mongodb-org

# Start and enable MongoDB
sudo systemctl start mongod
sudo systemctl enable mongod

# Verify installation
mongosh --version
```

#### 2. Install Node.js and Python

```bash
# Install Node.js 18+
curl -fsSL https://deb.nodesource.com/setup_18.x | sudo -E bash -
sudo apt install -y nodejs

# Install Python 3.9+
sudo apt install -y python3 python3-pip python3-venv

# Verify installations
node --version
python3 --version
```

#### 3. Clone and Setup Backend

```bash
# Clone repository
git clone <your-repository-url>
cd complete_project/python-backend

# Create virtual environment
python3 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
nano .env  # Edit with your settings
```

#### 4. Setup Frontend

```bash
cd ../frontend

# Install dependencies
npm install
```

#### 5. Start Services

```bash
# Terminal 1 - Backend
cd python-backend
source venv/bin/activate
uvicorn app:app --reload --port 8000

# Terminal 2 - Frontend
cd frontend
npm run dev
```

---

## ⚙️ Configuration

### Environment Variables

Create a `.env` file in the `python-backend` directory:

```env
# Database Configuration
MONGO_URI=mongodb://localhost:27017/sdlc_dashboard
DATABASE_NAME=sdlc_dashboard

# Security
SECRET_KEY=your-super-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Server Configuration
BACKEND_HOST=0.0.0.0
BACKEND_PORT=8000
FRONTEND_URL=http://localhost:5173

# Optional: Ollama/AI Configuration
OLLAMA_HOST=http://localhost:11434
OLLAMA_MODEL=llama2

# Optional: Logging
LOG_LEVEL=INFO
LOG_FILE=logs/app.log

# Optional: Email (for notifications)
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

### Frontend Configuration

Edit `frontend/src/lib/api.js` if needed:

```javascript
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000';
```

Create `frontend/.env` (optional):

```env
VITE_API_URL=http://localhost:8000
VITE_APP_NAME=ModelMate
VITE_APP_VERSION=1.0.0
```

### MongoDB Configuration

Default database structure:

```javascript
// Database: sdlc_dashboard
{
  users: {
    _id: ObjectId,
    username: String,
    email: String,
    hashed_password: String,
    created_at: Date,
    updated_at: Date
  },
  projects: {
    _id: ObjectId,
    user_id: String,
    name: String,
    description: String,
    sdlc_phase: String,
    tasks: Array,
    diagrams: Array,
    created_at: Date,
    updated_at: Date
  },
  chat_history: {
    _id: ObjectId,
    user_id: String,
    messages: Array,
    created_at: Date
  }
}
```

---

## 📖 Usage

### User Registration and Authentication

```bash
# API endpoints
POST /api/auth/register
POST /api/auth/login
GET  /api/auth/me
```

**Example using cURL:**

```bash
# Register new user
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "username": "johndoe",
    "email": "john@example.com",
    "password": "SecurePass123!"
  }'

# Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=johndoe&password=SecurePass123!"

# Response: { "access_token": "eyJ...", "token_type": "bearer" }
```

### Project Management

```bash
# Create project
POST /api/projects/
GET  /api/projects/
GET  /api/projects/{project_id}
PUT  /api/projects/{project_id}
DELETE /api/projects/{project_id}
```

**Example:**

```bash
# Create project (with token)
curl -X POST http://localhost:8000/api/projects/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "E-Commerce Platform",
    "description": "Online shopping system",
    "sdlc_phase": "Requirements"
  }'
```

### Diagram Generation

```bash
# Generate diagrams
POST /api/diagrams/class
POST /api/diagrams/sequence
POST /api/diagrams/usecase
```

### Paperly - Research Analysis

1. **Search ArXiv:**
   - Navigate to Paperly module
   - Enter search terms (e.g., "machine learning")
   - Browse and download papers

2. **Upload PDF:**
   - Click "Upload & Analyze"
   - Select PDF file
   - Wait for analysis (10-30 seconds)

3. **Compare Papers:**
   - Select 2+ papers from library
   - Click "Compare"
   - View side-by-side analysis

---

## 📚 API Documentation

### Authentication Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/auth/register` | Register new user | No |
| POST | `/api/auth/login` | User login | No |
| GET | `/api/auth/me` | Get current user | Yes |
| POST | `/api/auth/logout` | Logout user | Yes |

### Project Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| GET | `/api/projects/` | List all projects | Yes |
| POST | `/api/projects/` | Create project | Yes |
| GET | `/api/projects/{id}` | Get project details | Yes |
| PUT | `/api/projects/{id}` | Update project | Yes |
| DELETE | `/api/projects/{id}` | Delete project | Yes |

### Diagram Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/diagrams/class` | Generate class diagram | Yes |
| POST | `/api/diagrams/sequence` | Generate sequence diagram | Yes |
| POST | `/api/diagrams/usecase` | Generate use case diagram | Yes |
| GET | `/api/diagrams/{id}` | Get diagram | Yes |

### Paperly Endpoints

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/paperly/upload` | Upload PDF | Yes |
| POST | `/api/paperly/analyze` | Analyze paper | Yes |
| GET | `/api/paperly/library` | Get user library | Yes |
| POST | `/api/paperly/compare` | Compare papers | Yes |
| GET | `/api/paperly/search` | Search ArXiv | Yes |

**Interactive API Documentation:**
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

---

## 📁 Project Structure

```
complete_project/
├── frontend/                      # React Frontend Application
│   ├── public/                   # Static assets
│   ├── src/
│   │   ├── components/          # React components
│   │   │   ├── auth/           # Authentication components
│   │   │   ├── dashboard/      # Dashboard views
│   │   │   ├── diagrams/       # Diagram components
│   │   │   ├── paperly/        # Paperly module
│   │   │   └── ui/            # Reusable UI components
│   │   ├── contexts/          # React Context providers
│   │   │   ├── AuthContext.jsx
│   │   │   └── ThemeContext.jsx
│   │   ├── hooks/             # Custom React hooks
│   │   │   ├── useAuth.js
│   │   │   ├── useProjects.js
│   │   │   └── useAPI.js
│   │   ├── lib/              # Utilities and helpers
│   │   │   ├── api.js       # API client
│   │   │   └── utils.js
│   │   ├── App.jsx          # Main App component
│   │   └── main.jsx         # Entry point
│   ├── package.json
│   ├── vite.config.js
│   └── tailwind.config.js
│
├── python-backend/              # FastAPI Backend Application
│   ├── api/                    # API route handlers
│   │   ├── __init__.py
│   │   ├── auth_secure.py     # Authentication routes
│   │   ├── project.py         # Project CRUD routes
│   │   ├── diagrams_enhanced.py   # Diagram generation
│   │   ├── rag.py            # AI/RAG routes
│   │   └── paperly_api.py    # Paperly routes
│   ├── config/               # Configuration modules
│   │   ├── __init__.py
│   │   └── database.py       # MongoDB connection
│   ├── models/               # Data models
│   │   ├── __init__.py
│   │   ├── user.py          # User model
│   │   └── projects.py      # Project model
│   ├── modules/             # Feature modules
│   │   ├── class_diagram/   # Class diagram generator
│   │   ├── sequence_diagram/    # Sequence diagram generator
│   │   └── usecase_diagram/     # Use case diagram generator
│   ├── services/            # Business logic
│   │   ├── __init__.py
│   │   └── ollama_service.py    # AI service
│   ├── paperly/            # Research analysis module
│   │   ├── ai_analyzer.py
│   │   ├── pdf_processor.py
│   │   ├── paper_downloader.py
│   │   ├── paper_comparator.py
│   │   └── nlp_analyzer.py
│   ├── utils/              # Utility functions
│   ├── tests/              # Test files
│   ├── logs/               # Application logs
│   ├── diagrams/           # Generated diagrams
│   ├── uploads/            # Uploaded files
│   ├── app.py             # FastAPI application
│   ├── requirements.txt
│   └── .env.example
│
├── docs/                   # Documentation
│   ├── database_schema.md
│   └── README_docs.md
│
├── .gitignore
├── README.md              # This file
├── DATABASE_SETUP_GUIDE.md
├── QUICK_START.md
├── start_servers.bat      # Windows startup script
└── start_backend.bat      # Windows backend script
```

---

## 🔧 Development

### Backend Development

```bash
cd python-backend

# Activate virtual environment
source venv/bin/activate  # Linux/macOS
.\venv\Scripts\Activate   # Windows

# Run with hot reload
uvicorn app:app --reload --port 8000

# Run with custom host/port
uvicorn app:app --host 0.0.0.0 --port 8080 --reload

# Access API docs
# http://localhost:8000/docs
```

### Frontend Development

```bash
cd frontend

# Start development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Lint code
npm run lint

# Format code (if configured)
npm run format
```

### Database Management

```bash
# Connect to MongoDB
mongosh mongodb://localhost:27017/sdlc_dashboard

# Show databases
show dbs

# Use database
use sdlc_dashboard

# Show collections
show collections

# Query users
db.users.find().pretty()

# Query projects
db.projects.find({ user_id: "user123" }).pretty()

# Drop database (caution!)
db.dropDatabase()
```

### Seed Database

```bash
cd python-backend

# Run seeding script
python seed_data.py

# Or use MongoDB Compass to import JSON files
```

---

## 🧪 Testing

### Backend Tests

```bash
cd python-backend

# Install test dependencies
pip install pytest pytest-asyncio httpx

# Run all tests
pytest

# Run with coverage
pytest --cov=. --cov-report=html

# Run specific test file
pytest tests/test_auth.py

# Run specific test
pytest tests/test_auth.py::test_register_user
```

### Frontend Tests

```bash
cd frontend

# Install test dependencies
npm install --save-dev vitest @testing-library/react

# Run tests
npm run test

# Run with coverage
npm run test:coverage

# Run in watch mode
npm run test:watch
```

### API Testing with cURL

```bash
# Health check
curl http://localhost:8000/

# Register user
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{"username":"test","email":"test@test.com","password":"Test123!"}'

# Login
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=test&password=Test123!"

# Get projects (with token)
curl http://localhost:8000/api/projects/ \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

---

## 🚀 Deployment

### Docker Deployment (Recommended)

Create `docker-compose.yml`:

```yaml
version: '3.8'

services:
  mongodb:
    image: mongo:6.0
    container_name: modelmate-mongodb
    ports:
      - "27017:27017"
    volumes:
      - mongodb_data:/data/db
    environment:
      MONGO_INITDB_DATABASE: sdlc_dashboard

  backend:
    build: ./python-backend
    container_name: modelmate-backend
    ports:
      - "8000:8000"
    environment:
      MONGO_URI: mongodb://mongodb:27017/sdlc_dashboard
      SECRET_KEY: ${SECRET_KEY}
    depends_on:
      - mongodb
    volumes:
      - ./python-backend:/app

  frontend:
    build: ./frontend
    container_name: modelmate-frontend
    ports:
      - "5173:5173"
    environment:
      VITE_API_URL: http://localhost:8000
    depends_on:
      - backend

volumes:
  mongodb_data:
```

**Deploy:**

```bash
# Build and start
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down

# Rebuild
docker-compose up -d --build
```

### Production Deployment (Linux Server)

```bash
# 1. Install dependencies
sudo apt update
sudo apt install -y nginx certbot python3-certbot-nginx

# 2. Clone repository
git clone <your-repo> /var/www/modelmate
cd /var/www/modelmate

# 3. Setup backend
cd python-backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install gunicorn

# 4. Create systemd service
sudo nano /etc/systemd/system/modelmate-backend.service
```

Service file:

```ini
[Unit]
Description=ModelMate Backend
After=network.target

[Service]
User=www-data
WorkingDirectory=/var/www/modelmate/python-backend
Environment="PATH=/var/www/modelmate/python-backend/venv/bin"
ExecStart=/var/www/modelmate/python-backend/venv/bin/gunicorn -w 4 -k uvicorn.workers.UvicornWorker app:app --bind 0.0.0.0:8000

[Install]
WantedBy=multi-user.target
```

```bash
# 5. Build frontend
cd ../frontend
npm install
npm run build

# 6. Configure Nginx
sudo nano /etc/nginx/sites-available/modelmate
```

Nginx configuration:

```nginx
server {
    listen 80;
    server_name yourdomain.com;

    # Frontend
    location / {
        root /var/www/modelmate/frontend/dist;
        try_files $uri $uri/ /index.html;
    }

    # Backend API
    location /api {
        proxy_pass http://localhost:8000;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

```bash
# 7. Enable and start services
sudo ln -s /etc/nginx/sites-available/modelmate /etc/nginx/sites-enabled/
sudo nginx -t
sudo systemctl restart nginx
sudo systemctl enable modelmate-backend
sudo systemctl start modelmate-backend

# 8. Setup SSL
sudo certbot --nginx -d yourdomain.com
```

---

## 🐛 Troubleshooting

### MongoDB Connection Issues

**Problem**: `pymongo.errors.ServerSelectionTimeoutError`

**Solutions**:
```bash
# Check MongoDB status
# Windows:
sc query MongoDB

# macOS:
brew services list

# Linux:
sudo systemctl status mongod

# Restart MongoDB
# Windows:
net stop MongoDB
net start MongoDB

# macOS:
brew services restart mongodb-community@6.0

# Linux:
sudo systemctl restart mongod

# Check connection
mongosh mongodb://localhost:27017
```

### Backend Startup Errors

**Problem**: `ModuleNotFoundError`

**Solution**:
```bash
# Verify virtual environment
which python  # Should show venv path

# Reinstall dependencies
pip install --upgrade pip
pip install -r requirements.txt --force-reinstall
```

**Problem**: Port 8000 already in use

**Solution**:
```bash
# Find process using port
# Windows:
netstat -ano | findstr :8000
taskkill /PID <PID> /F

# Linux/macOS:
lsof -i :8000
kill -9 <PID>

# Or use different port
uvicorn app:app --port 8001
```

### Frontend Issues

**Problem**: `npm install` fails

**Solution**:
```bash
# Clear cache
npm cache clean --force

# Delete node_modules
rm -rf node_modules package-lock.json

# Reinstall
npm install
```

**Problem**: CORS errors

**Solution**: Check backend `app.py` CORS configuration:
```python
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]
```

### Common Error Messages

| Error | Cause | Solution |
|-------|-------|----------|
| `Authentication failed` | Invalid credentials | Check username/password |
| `Token expired` | JWT token expired | Login again |
| `Project not found` | Invalid project ID | Check project exists |
| `MongoDB connection timeout` | MongoDB not running | Start MongoDB service |
| `CORS policy` | Frontend URL not allowed | Update CORS settings |

###Logs Location

- **Backend logs**: `python-backend/logs/app.log`
- **MongoDB logs**: 
  - Windows: `C:\Program Files\MongoDB\Server\6.0\log\`
  - macOS: `/usr/local/var/log/mongodb/`
  - Linux: `/var/log/mongodb/`
- **Nginx logs**: `/var/log/nginx/error.log`

---

## 🤝 Contributing

We welcome contributions! Please follow these guidelines:

### Development Workflow

1. **Fork the repository**
2. **Create feature branch**:
   ```bash
   git checkout -b feature/amazing-feature
   ```
3. **Make changes** and commit:
   ```bash
   git commit -m "Add amazing feature"
   ```
4. **Push to branch**:
   ```bash
   git push origin feature/amazing-feature
   ```
5. **Open Pull Request**

### Code Standards

- **Python**: Follow PEP 8, use type hints
- **JavaScript**: Follow ESLint rules, use ES6+
- **Commits**: Use conventional commits (feat:, fix:, docs:)
- **Tests**: Add tests for new features

### Pull Request Checklist

- [ ] Code follows project style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex code
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] All tests passing
- [ ] No new warnings

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```
MIT License

Copyright (c) 2026 ModelMate

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

---

## 📞 Support

### Documentation

- [Quick Start Guide](QUICK_START.md)
- [Database Setup](DATABASE_SETUP_GUIDE.md)
- [Paperly Guide](PAPERLY_QUICKSTART.md)
- [Architecture Diagrams](SYSTEM_ARCHITECTURE_DIAGRAMS.md)
- [Business Overview](MODELMATE_BUSINESS_OVERVIEW.md)

### Community

- **Issues**: [GitHub Issues](https://github.com/your-repo/issues)
- **Discussions**: [GitHub Discussions](https://github.com/your-repo/discussions)
- **Wiki**: [Project Wiki](https://github.com/your-repo/wiki)

### Contact

- **Email**: support@modelmate.com
- **Twitter**: [@ModelMate](https://twitter.com/modelmate)
- **Discord**: [Join Server](https://discord.gg/modelmate)

---

## 🎯 Roadmap

### Version 1.1 (Q2 2026)
- [ ] Real-time collaboration
- [ ] WebSocket support
- [ ] Advanced diagram editing
- [ ] Export to multiple formats (PDF, SVG, PNG)

### Version 1.2 (Q3 2026)
- [ ] Mobile app (React Native)
- [ ] Offline mode
- [ ] Advanced AI features
- [ ] Integration with GitHub/GitLab

### Version 2.0 (Q4 2026)
- [ ] Multi-tenant support
- [ ] Advanced analytics dashboard
- [ ] Custom workflow automation
- [ ] Third-party plugin system

---

## 🙏 Acknowledgments

- FastAPI for the amazing backend framework
- React and Vite teams for frontend tools
- MongoDB for the flexible database
- PlantUML for diagram generation
- Radix UI for beautiful components
- The open-source community

---

## 📊 Stats

![GitHub stars](https://img.shields.io/github/stars/your-repo/modelmate)
![GitHub forks](https://img.shields.io/github/forks/your-repo/modelmate)
![GitHub issues](https://img.shields.io/github/issues/your-repo/modelmate)
![GitHub pull requests](https://img.shields.io/github/issues-pr/your-repo/modelmate)
![License](https://img.shields.io/github/license/your-repo/modelmate)

---

<div align="center">

**Made with ❤️ by the ModelMate Team**

[Website](https://modelmate.com) • [Documentation](https://docs.modelmate.com) • [Blog](https://blog.modelmate.com)

</div>

### Option 2: MongoDB Docker
```bash
docker run --name modelmate-mongodb \
  -p 27017:27017 \
  -e MONGO_INITDB_DATABASE=sdlc_dashboard \
  -v mongodb_data:/data/db \
  -d mongo:6.0
```

### Option 3: MongoDB Atlas (Cloud)
1. Create free account at [mongodb.com/cloud/atlas](https://www.mongodb.com/cloud/atlas)
2. Create a free cluster
3. Get connection string: `mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/sdlc_dashboard`

### Verify Installation
```bash
# Connect with MongoDB Shell
mongosh

# Or test connection
mongosh mongodb://localhost:27017/sdlc_dashboard
```

📚 **For detailed MongoDB setup instructions, see:** [DATABASE_SETUP_GUIDE.md](./DATABASE_SETUP_GUIDE.md)

## 🔧 Backend Setup

1. **Navigate to backend directory:**
   ```bash
   cd python-backend
   ```

2. **Create virtual environment:**
   ```bash
   python -m venv venv
   
   # Activate virtual environment
   # Windows:
   venv\Scripts\activate
   
   # macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Create environment file:**
   ```bash
   # Create .env file in python-backend directory
   touch .env  # Linux/macOS
   # Or create manually on Windows
   ```

5. **Configure environment variables (.env):**
   ```env
   # MongoDB Configuration
   MONGO_URI=mongodb://localhost:27017/sdlc_dashboard
   
   # Alternative configurations:
   # MongoDB with authentication:
   # MONGO_URI=mongodb://username:password@localhost:27017/sdlc_dashboard
   
   # MongoDB Atlas (cloud):
   # MONGO_URI=mongodb+srv://username:password@cluster0.xxxxx.mongodb.net/sdlc_dashboard?retryWrites=true&w=majority
   
   # JWT Configuration  
   SECRET_KEY=your-super-secret-jwt-key-change-this-in-production
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   
   # API Configuration
   API_HOST=0.0.0.0
   API_PORT=8000
   
   # CORS Configuration
   FRONTEND_URL=http://localhost:5173
   
   # Optional: Ollama Configuration (for AI features)
   OLLAMA_BASE_URL=http://localhost:11434
   OLLAMA_MODEL=llama2
   ```

6. **Initialize database:**
   ```bash
   # Database will auto-initialize when backend starts
   # Collections and indexes are created automatically
   
   # Start the server
   python -m uvicorn app:app --reload --port 8000
   ```

7. **Start the backend server:**
   ```bash
   uvicorn app:app --reload --port 8000
   ```

   ✅ Backend should be running at: `http://localhost:8000`
   📖 API Documentation: `http://localhost:8000/docs`

## ⚛️ Frontend Setup

1. **Navigate to frontend directory:**
   ```bash
   cd frontend
   ```

2. **Install dependencies:**
   ```bash
   npm install
   ```

3. **Configure environment (optional):**
   Create `.env` file in frontend directory:
   ```env
   VITE_API_BASE_URL=http://localhost:8000
   VITE_APP_TITLE=ModelMate
   ```

4. **Start development server:**
   ```bash
   npm run dev
   ```

   ✅ Frontend should be running at: `http://localhost:5173`

## 🧪 Testing the Complete System

Run the comprehensive test suite:

```bash
# Ensure both backend and frontend are running
# In project root directory:
python test_ai_generation.py
```

This will test:
- ✅ API connectivity
- ✅ AI project generation
- ✅ Database storage
- ✅ Data retrieval
- ✅ Cross-domain functionality

## 🎯 Key Features

### Core Functionality
- 🔐 **JWT Authentication** - Secure login/register system
- 📊 **Interactive Dashboard** - Project overview and management
- 🤖 **AI Project Generation** - Generate projects from natural language
- 📈 **Project Analytics** - Visual project metrics and insights

### Diagram Generation
- 📊 **Class Diagrams** - Auto-generate UML class diagrams
- 🔄 **Sequence Diagrams** - Visualize interaction flows
- 👥 **Use Case Diagrams** - Map user interactions
- ⏱️ **SDLC Timeline** - Track development lifecycle

### Advanced Features
- 🎨 **Theme System** - Light/dark mode support
- 📱 **Responsive Design** - Mobile-friendly interface
- 🔍 **Project Search** - Advanced filtering and search
- 💬 **Help Bot** - AI-powered assistance

### 🧠 Paperly - Research Paper Analyzer (NEW!)
- 🔍 **ArXiv Search** - Search and download research papers
- 📤 **PDF Upload** - Analyze your own research papers
- 🧠 **NLP Analysis** - AI-powered paper analysis without API keys
- 📚 **Library Management** - Organize and manage analyzed papers
- 🔄 **Paper Comparison** - Compare multiple papers side-by-side
- 💡 **Smart Recommendations** - Get AI-powered implementation suggestions

> **Quick Start:** See [`PAPERLY_QUICKSTART.md`](PAPERLY_QUICKSTART.md) for setup instructions
> 
> **Documentation:** See [`PAPERLY_DOCUMENTATION_INDEX.md`](PAPERLY_DOCUMENTATION_INDEX.md) for complete docs

## 📡 API Endpoints

### Authentication
- `POST /api/auth/register` - User registration
- `POST /api/auth/login` - User login
- `GET /api/auth/me` - Get current user

### Projects
- `GET /api/projects/` - List all projects
- `POST /api/projects/generate` - Generate AI project
- `GET /api/projects/categories/mappings` - Get domain mappings
- `GET /api/projects/raw` - Get raw project data

### Diagrams
- `POST /api/diagrams/class` - Generate class diagram
- `POST /api/diagrams/sequence` - Generate sequence diagram
- `POST /api/diagrams/usecase` - Generate use case diagram

## 🔧 Development Commands

### Backend Commands
```bash
# Development with auto-reload
uvicorn app:app --reload --port 8000

# Production mode
uvicorn app:app --host 0.0.0.0 --port 8000

# Run tests
pytest

# MongoDB operations (via mongosh)
mongosh mongodb://localhost:27017/sdlc_dashboard
```

### Frontend Commands
```bash
# Development server
npm run dev

# Production build
npm run build

# Preview production build
npm run preview

# Code quality
npm run lint
npm run lint:fix
npm run format
```

## 🚨 Common Issues & Solutions

### 1. Frontend Build Errors

#### Issue: "Could not resolve '../lib/auth' from AuthContext.jsx"
**Solution:** The project uses path aliases. Ensure all imports use the `@/` alias:
```javascript
// ❌ Wrong - relative imports
import { AuthService } from '../lib/auth';
import LoadingSpinner from '../LoadingSpinner';

// ✅ Correct - alias imports  
import { AuthService } from '@/lib/auth';
import LoadingSpinner from '@/components/LoadingSpinner';
```

#### Issue: Build fails with module resolution errors
**Solution:** 
1. Clear node_modules and reinstall:
```bash
cd frontend
rm -rf node_modules package-lock.json
npm cache clean --force
npm install
```

2. Verify vite.config.js has correct alias configuration:
```javascript
resolve: {
  alias: {
    '@': path.resolve(__dirname, './src'),
  },
}
```

### 2. Backend Won't Start
```bash
# Check if port 8000 is already in use
netstat -an | grep 8000

# Kill existing process
# Windows: taskkill /PID <pid> /F
# Linux/macOS: kill -9 <pid>

# Check Python virtual environment
which python
pip list
```

### 2. Database Connection Issues
```bash
# Test MongoDB connection
mongosh mongodb://localhost:27017/sdlc_dashboard

# Check if MongoDB is running
# Windows: 
sc query MongoDB
net start MongoDB

# macOS: 
brew services list | grep mongodb
brew services start mongodb-community@6.0

# Linux: 
sudo systemctl status mongod
sudo systemctl start mongod

# Check MongoDB logs
# Windows: C:\Program Files\MongoDB\Server\6.0\log\
# macOS: /usr/local/var/log/mongodb/
# Linux: /var/log/mongodb/mongod.log
```

### 3. Frontend Build Issues
```bash
# Clear cache and reinstall
rm -rf node_modules package-lock.json
npm cache clean --force
npm install

# Check Node.js version
node --version  # Should be 18+
```

### 4. CORS Issues
- Ensure backend CORS settings include frontend URL
- Check browser console for CORS errors
- Verify `FRONTEND_URL` in backend `.env` file

### 5. Authentication Issues
```bash
# Clear browser storage
# F12 -> Application -> Storage -> Clear

# Check JWT token in localStorage
# F12 -> Application -> Local Storage
```

## 🐳 Docker Deployment (Optional)

### Backend Dockerfile
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
EXPOSE 8000
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
```

### Frontend Dockerfile
```dockerfile
FROM node:18-alpine
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
RUN npm run build
EXPOSE 5173
CMD ["npm", "run", "preview"]
```

### Docker Compose
```yaml
version: '3.8'
services:
  backend:
    build: ./python-backend
    ports:
      - "8000:8000"
    environment:
      - MONGO_URI=mongodb://mongodb:27017/sdlc_dashboard
    depends_on:
      - mongodb
  
  frontend:
    build: ./frontend
    ports:
      - "5173:5173"
    depends_on:
      - backend
  
  mongodb:
    image: mongo:6.0
    ports:
      - "27017:27017"
    environment:
      MONGO_INITDB_DATABASE: sdlc_dashboard
    volumes:
      - mongodb_data:/data/db

volumes:
  mongodb_data:
```

## 📚 Additional Resources

- **FastAPI Documentation:** https://fastapi.tiangolo.com/
- **React Documentation:** https://react.dev/
- **Vite Documentation:** https://vitejs.dev/
- **MongoDB Documentation:** https://docs.mongodb.com/
- **PyMongo Documentation:** https://pymongo.readthedocs.io/

📘 **For comprehensive database setup, see:** [DATABASE_SETUP_GUIDE.md](./DATABASE_SETUP_GUIDE.md)

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature/amazing-feature`
3. Commit changes: `git commit -m 'Add amazing feature'`
4. Push to branch: `git push origin feature/amazing-feature`
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👥 Team

- **Frontend Lead** - React/UI development
- **Backend Lead** - FastAPI/Database development  
- **DevOps Lead** - Deployment/Infrastructure
- **QA Lead** - Testing/Quality assurance

---

💡 **Need Help?** Check the troubleshooting section above or open an issue in the repository.
