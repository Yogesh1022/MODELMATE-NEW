import logging
import sys
from logging.handlers import RotatingFileHandler
from pathlib import Path
from datetime import datetime

# Create logs directory if it doesn't exist
LOGS_DIR = Path(__file__).parent.parent / "logs"
LOGS_DIR.mkdir(exist_ok=True)

# Configure the logger
def setup_logger():
    # Create a logger
    logger = logging.getLogger("modelmate")
    logger.setLevel(logging.INFO)

    # Create formatters
    file_formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - [%(name)s] - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )
    console_formatter = logging.Formatter(
        '%(asctime)s - %(levelname)s - %(message)s',
        datefmt='%H:%M:%S'
    )

    # Create a rotating file handler
    log_file = LOGS_DIR / f"modelmate_{datetime.now().strftime('%Y-%m-%d')}.log"
    file_handler = RotatingFileHandler(
        log_file,
        maxBytes=10*1024*1024,  # 10MB
        backupCount=5
    )
    file_handler.setFormatter(file_formatter)
    file_handler.setLevel(logging.INFO)

    # Create console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(console_formatter)
    console_handler.setLevel(logging.INFO)

    # Add handlers to logger
    logger.addHandler(file_handler)
    logger.addHandler(console_handler)

    return logger

# Create logger instance
logger = setup_logger()

def log_endpoint_access(request, endpoint, method):
    """Log API endpoint access"""
    logger.info(f"Access: {method} {endpoint} - Client IP: {request.client.host}")

def log_auth_event(event_type, username, success, details=None):
    """Log authentication events"""
    status = "Success" if success else "Failed"
    msg = f"Auth {event_type} - {status} - User: {username}"
    if details:
        msg += f" - Details: {details}"
    
    if success:
        logger.info(msg)
    else:
        logger.warning(msg)

def log_project_event(event_type, project_id, user_id, details=None):
    """Log project-related events"""
    msg = f"Project {event_type} - Project ID: {project_id} - User ID: {user_id}"
    if details:
        msg += f" - Details: {details}"
    logger.info(msg)

def log_diagram_event(event_type, diagram_type, project_id, user_id, details=None):
    """Log diagram generation events"""
    msg = f"Diagram {event_type} - Type: {diagram_type} - Project ID: {project_id} - User ID: {user_id}"
    if details:
        msg += f" - Details: {details}"
    logger.info(msg)

def log_error(error, endpoint=None, user_id=None):
    """Log error events"""
    msg = f"Error: {str(error)}"
    if endpoint:
        msg += f" - Endpoint: {endpoint}"
    if user_id:
        msg += f" - User ID: {user_id}"
    logger.error(msg)
