from fastapi import FastAPI, HTTPException, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import JSONResponse
import os
from dotenv import load_dotenv
import logging
from contextlib import asynccontextmanager

# Load environment variables
load_dotenv()

# Configure CORS settings
origins = [
    "http://localhost:5173",  # Vite's default development port
    "http://localhost:3000",
    "http://127.0.0.1:5173",
    "http://127.0.0.1:3000",
    "http://localhost:8000",
]

# Import database configuration
from config.database import init_db

# Import routers (we'll create simple ones if they don't exist)
try:
    from api.auth_secure import router as auth_router
except ImportError:
    print("Warning: auth_secure router not found, skipping...")
    auth_router = None

try:
    from api.project import router as project_router
except ImportError:
    print("Warning: project router not found, skipping...")
    project_router = None

try:
    from api.diagrams_enhanced import diagrams_router
except ImportError:
    try:
        from api.diagrams import router as diagrams_router
    except ImportError:
        print("Warning: diagrams router not found, skipping...")
        diagrams_router = None

try:
    from api.rag import router as rag_router
except ImportError:
    print("Warning: RAG router not found, skipping...")
    rag_router = None

try:
    from api.help import router as help_router
except ImportError:
    print("Warning: Help router not found, skipping...")
    help_router = None

try:
    from api.paperly_api import router as paperly_router
except ImportError:
    print("Warning: Paperly router not found, skipping...")
    paperly_router = None

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    logger.info("Starting SDLC Dashboard API...")
    # Initialize database
    try:
        init_db(os.getenv('MONGO_URI', 'mongodb://localhost:27017/sdlc_dashboard'))
        logger.info("Database initialized successfully")
    except Exception as e:
        logger.error(f"Database initialization failed: {e}")
    yield
    # Shutdown
    logger.info("Shutting down SDLC Dashboard API...")

# Create FastAPI app
app = FastAPI(
    title="SDLC Dashboard API",
    description="API for Software Development Life Cycle Dashboard",
    version="1.0.0",
    lifespan=lifespan
)

# Configure CORS
cors_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:5173,http://localhost:5174,http://localhost:5175,http://localhost:5176").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=cors_origins,
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE", "OPTIONS"],
    allow_headers=["*"],
)

# Include routers if they exist
if auth_router:
    app.include_router(auth_router, prefix="/api/auth", tags=["Authentication"])

if project_router:
    app.include_router(project_router, prefix="/api/projects", tags=["Projects"])

if diagrams_router:
    app.include_router(diagrams_router, prefix="/api/diagrams", tags=["Diagrams"])

if rag_router:
    app.include_router(rag_router, prefix="/api/rag", tags=["RAG"])

if help_router:
    app.include_router(help_router, prefix="/api/help", tags=["Help"])

if paperly_router:
    app.include_router(paperly_router, tags=["Paperly"])

# Add CORS middleware
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=origins,
#     allow_credentials=True,
#     allow_methods=["*"],
#     allow_headers=["*"],
#     expose_headers=["*"]
# )

# Exception handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException):
    logger.error(f"HTTP Exception: {exc.status_code} - {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"error": exc.__class__.__name__, "message": exc.detail},
    )

@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception):
    logger.error(f"Server Error: {exc}")
    return JSONResponse(
        status_code=500,
        content={"error": "Internal Server Error", "message": str(exc) if os.getenv("DEBUG") == "true" else "An unexpected error occurred"},
    )

# Health check endpoint
@app.get("/api/health")
async def health_check():
    return {"status": "healthy", "message": "SDLC Dashboard API is running"}

@app.get("/")
async def root():
    return {"message": "SDLC Dashboard API", "version": "1.0.0"}

if __name__ == "__main__":
    import uvicorn
    port = int(os.getenv("PORT", 8000))
    host = os.getenv("HOST", "localhost")
    
    uvicorn.run(
        "app:app",
        host=host,
        port=port,
        reload=True if os.getenv("FLASK_ENV") == "development" else False,
        log_level="info"
    )
    
#     @app.errorhandler(403)
#     def forbidden(error):
#         return jsonify({
#             'error': 'Forbidden',
#             'message': 'Access denied'
#         }), 403
    
#     @app.errorhandler(404)
#     def not_found(error):
#         return jsonify({
#             'error': 'Not Found',
#             'message': 'Resource not found'
#         }), 404
    
#     @app.errorhandler(500)
#     def internal_error(error):
#         app.logger.error(f'Server Error: {error}')
#         return jsonify({
#             'error': 'Internal Server Error',
#             'message': 'Something went wrong'
#         }), 500
    
#     # JWT error handlers
#     @jwt.expired_token_loader
#     def expired_token_callback(jwt_header, jwt_payload):
#         return jsonify({
#             'error': 'Token Expired',
#             'message': 'The token has expired'
#         }), 401
    
#     @jwt.invalid_token_loader
#     def invalid_token_callback(error):
#         return jsonify({
#             'error': 'Invalid Token',
#             'message': 'The token is invalid'
#         }), 401
    
#     @jwt.unauthorized_loader
#     def missing_token_callback(error):
#         return jsonify({
#             'error': 'Authorization Required',
#             'message': 'Request does not contain an access token'
#         }), 401
    
#     return app

# app = create_app()

# if __name__ == '__main__':
#     port = int(os.getenv('PORT', 5000))
#     app.run(host='0.0.0.0', port=port, debug=os.getenv('FLASK_ENV') == 'development')

