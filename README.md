# ModelMate - Complete Project Management System

A full-stack application for managing software projects with AI-powered features, visualizations, and comprehensive project tracking.

## Getting Started

1. Clone the repository:
   ```bash
   git clone https://github.com/yourusername/modelmate.git
   cd modelmate
   ```

2. Set up backend and frontend (detailed instructions below)

## Project Structure

```
complete_project/
├── frontend/                   # React + Vite Frontend
│   ├── src/
│   │   ├── components/        # React components
│   │   │   ├── auth/         # Authentication components
│   │   │   ├── dashboard/    # Dashboard components
│   │   │   └── ui/          # Reusable UI components
│   │   ├── contexts/        # React contexts
│   │   ├── hooks/          # Custom React hooks
│   │   └── lib/            # Utility functions and API clients
│   ├── public/             # Static assets
│   └── package.json        # Frontend dependencies
│
├── python-backend/         # FastAPI Backend
│   ├── api/               # API routes and handlers
│   │   ├── auth.py       # Authentication endpoints
│   │   ├── project.py    # Project management endpoints
│   │   └── rag.py        # RAG system endpoints
│   ├── config/           # Configuration files
│   ├── models/           # Database models
│   ├── modules/          # Project modules
│   │   ├── class_diagram/    # Class diagram generation
│   │   ├── sequence_diagram/ # Sequence diagram generation
│   │   └── usecase_diagram/  # Use case diagram generation
│   ├── services/         # Business logic services
│   └── utils/            # Utility functions
```

## Prerequisites

- Python 3.11 or higher
- Node.js 16 or higher
- PostgreSQL database
- Ollama for AI features (optional)

## Backend Setup

1. Navigate to the backend directory:
   ```bash
   cd python-backend
   ```

2. Create a Python virtual environment:
   ```bash
   python -m venv venv
   ```

3. Activate the virtual environment:
   - Windows:
     ```bash
     venv\Scripts\activate
     ```
   - Unix/MacOS:
     ```bash
     source venv/bin/activate
     ```

4. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

5. Set up environment variables (create a .env file):
   ```env
   DATABASE_URL=postgresql://username:password@localhost:5432/modelmate
   SECRET_KEY=your_secret_key
   ALGORITHM=HS256
   ACCESS_TOKEN_EXPIRE_MINUTES=30
   ```

6. Run the backend server:
   ```bash
   uvicorn app:app --reload --port 8000
   ```

The backend API will be available at `http://localhost:8000`

## Frontend Setup

1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Start the development server:
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:5173`

## Features

- 🔐 Secure Authentication System
- 📊 Interactive Dashboard
- 🤖 AI-Powered Project Analysis
- 📝 Project Documentation Generation
- 📊 UML Diagram Generation
  - Class Diagrams
  - Sequence Diagrams
  - Use Case Diagrams
- 🔄 SDLC Timeline Tracking
- 👥 Team Collaboration Tools

## API Documentation

After starting the backend server, you can access:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## Development Commands

### Backend

```bash
# Run tests
pytest

# Run with debug logging
uvicorn app:app --reload --log-level debug

# Generate database migrations
alembic revision --autogenerate -m "migration message"

# Apply migrations
alembic upgrade head
```

### Frontend

```bash
# Development server
npm run dev

# Build for production
npm run build

# Preview production build
npm run preview

# Lint code
npm run lint

# Format code
npm run format
```

## Troubleshooting

1. Backend Database Issues:
   - Ensure PostgreSQL is running
   - Check database connection string
   - Verify all migrations are applied

2. Frontend Build Issues:
   - Clear npm cache: `npm cache clean --force`
   - Delete node_modules: `rm -rf node_modules`
   - Reinstall dependencies: `npm install`

3. Authentication Issues:
   - Check if backend is running
   - Verify JWT token in localStorage
   - Ensure correct API endpoint configuration

## Contributing

1. Fork the repository
2. Create your feature branch: `git checkout -b feature/my-new-feature`
3. Commit your changes: `git commit -am 'Add some feature'`
4. Push to the branch: `git push origin feature/my-new-feature`
5. Submit a pull request

## License

This project is licensed under the MIT License - see the LICENSE file for details.
