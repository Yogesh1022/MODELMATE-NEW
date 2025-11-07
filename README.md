# ModelMate - Complete Project Management System

A full-stack application for managing software projects with AI-powered features, visualizations, and comprehensive project tracking. Built with React + Vite frontend and FastAPI backend with MongoDB database.

## 🚀 Quick Start

```bash
git clone <your-repository-url>
cd complete_project
```

## 📁 Project Structure

```
complete_project/
├── frontend/                   # React + Vite Frontend (Port 5173)
│   ├── src/
│   │   ├── components/        # React components
│   │   │   ├── auth/         # Login, Register, AuthGuard
│   │   │   ├── dashboard/    # Dashboard, ProjectSelector, DiagramViewer
│   │   │   ├── diagrams/     # SDLCTimeline, UML diagram components
│   │   │   └── ui/          # Button, Input, Card, LoadingSpinner
│   │   ├── contexts/        # AuthContext, ThemeContext
│   │   ├── hooks/          # useAuth, useProjects, useAPI
│   │   ├── lib/            # API client, utilities
│   │   └── styles/         # CSS modules and global styles
│   ├── public/             # Static assets
│   ├── package.json        # Frontend dependencies
│   └── vite.config.js      # Vite configuration
│
├── python-backend/         # FastAPI Backend (Port 8000)
│   ├── api/               # API routes
│   │   ├── auth.py       # JWT authentication endpoints
│   │   ├── project.py    # Project CRUD endpoints
│   │   └── rag.py        # AI/RAG system endpoints
│   ├── config/           # Database and app configuration
│   ├── models/           # SQLAlchemy database models
│   ├── modules/          # Domain-specific modules
│   │   ├── class_diagram/    # Class diagram generation
│   │   ├── sequence_diagram/ # Sequence diagram generation
│   │   └── usecase_diagram/  # Use case diagram generation
│   ├── services/         # Business logic
│   │   ├── ollama_service.py # AI project generation
│   │   └── project_service.py # Project management logic
│   ├── utils/            # Helper functions
│   ├── app.py           # FastAPI main application
│   └── requirements.txt  # Python dependencies
│
├── test_ai_generation.py  # End-to-end testing script
└── README.md              # This file
```

## 🔧 Prerequisites

### Required Software
- **Python 3.9+** (tested with 3.11)
- **Node.js 18+** and npm
- **MongoDB 6.0+** (Community or Atlas)
- **Git**

### Optional (for AI features)
- **Ollama** - For local AI model serving
- **Docker** - For containerized deployment
- **MongoDB Compass** - GUI for MongoDB management

## 🍃 Database Setup (MongoDB)

### Option 1: Local MongoDB Installation

#### Windows:
1. Download MongoDB Community Server from [mongodb.com](https://www.mongodb.com/try/download/community)
2. Run the installer and choose "Complete" installation
3. Install as a Windows Service (recommended)
4. Start MongoDB:
   ```bash
   net start MongoDB
   ```

#### macOS:
```bash
# Install via Homebrew
brew tap mongodb/brew
brew install mongodb-community@6.0

# Start MongoDB service
brew services start mongodb-community@6.0
```

#### Linux (Ubuntu/Debian):
```bash
# Import MongoDB GPG key and add repository
curl -fsSL https://pgp.mongodb.com/server-6.0.asc | sudo gpg --dearmor -o /etc/apt/trusted.gpg.d/mongodb-6.gpg

# Install MongoDB
sudo apt update
sudo apt install -y mongodb-org

# Start MongoDB service
sudo systemctl start mongod
sudo systemctl enable mongod
```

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
