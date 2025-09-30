from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
import logging
import os
from typing import Optional

logger = logging.getLogger(__name__)

# Global database connection
client: Optional[MongoClient] = None
db = None

def init_db(mongo_uri: str):
    """Initialize MongoDB connection"""
    global client, db
    
    try:
        logger.info(f"Attempting to connect to MongoDB: {mongo_uri}")
        client = MongoClient(mongo_uri)
        
        # Test the connection
        client.admin.command('ping')
        logger.info("MongoDB ping successful")
        
        # Get database name from URI or use default
        db_name = mongo_uri.split('/')[-1] if '/' in mongo_uri else 'sdlc_dashboard'
        db = client[db_name]
        logger.info(f"Database instance created: {db_name}")
        
        # Create indexes for better performance
        create_indexes()
        logger.info("Database indexes created")
        
        logger.info(f"Successfully connected to MongoDB: {db_name}")
        
    except ConnectionFailure as e:
        logger.error(f"Failed to connect to MongoDB: {e}")
        raise e
    except Exception as e:
        logger.error(f"Unexpected error during database initialization: {e}")
        raise e
        
def get_db():
    """Get database instance"""
    global client, db
    
    # If db is not initialized, try to initialize it
    if db is None:
        try:
            mongo_uri = 'mongodb://localhost:27017/sdlc_dashboard'
            init_db(mongo_uri)
        except Exception as e:
            logger.error(f"Failed to initialize database in get_db(): {e}")
            raise ConnectionFailure(f"Database not available: {e}")
    
    if db is None:
        raise ConnectionFailure("Database not initialized")
    return db

def create_indexes():
    """Create database indexes for better performance"""
    try:
        # Users collection indexes
        db.users.create_index("email", unique=True)
        db.users.create_index("username", unique=True)
        
        # Projects collection indexes
        db.projects.create_index([("name", "text"), ("description", "text"), ("idea", "text")])
        db.projects.create_index("category")
        db.projects.create_index("createdAt")
        
        # Embeddings collection indexes
        db.project_embeddings.create_index("projectId")
        db.project_embeddings.create_index("domain")
        db.paper_embeddings.create_index("paperId")
        db.paper_embeddings.create_index("topic")
        
        logger.info("Successfully created database indexes")
    except Exception as e:
        logger.error(f"Failed to create indexes: {e}")
        raise
        
#         # Research papers collection indexes
#         db.research_papers.create_index([("title", "text"), ("abstract", "text")])
#         db.research_papers.create_index("topic")
#         db.research_papers.create_index("publishedDate")
        
#         logger.info("Database indexes created successfully")
        
#     except Exception as e:
#         logger.warning(f"Index creation warning: {e}")

# def get_db():
#     """Get database instance"""
#     return db

# def close_db():
#     """Close database connection"""
#     global client
#     if client:
#         client.close()
#         logger.info("Database connection closed")

from pymongo import MongoClient
from pymongo.errors import ConnectionFailure
import logging

logger = logging.getLogger(__name__)

# Global database connection
db = None
client = None

def init_db(mongo_uri):
    """Initialize MongoDB connection"""
    global db, client
    
    try:
        client = MongoClient(mongo_uri)
        # Test the connection
        client.admin.command('ping')
        
        # Get database name from URI or use default
        db_name = mongo_uri.split('/')[-1] if '/' in mongo_uri else 'sdlc_dashboard'
        db = client[db_name]
        
        # Create indexes for better performance
        create_indexes()
        
        logger.info(f"Successfully connected to MongoDB: {db_name}")
        
    except ConnectionFailure as e:
        logger.error(f"Failed to connect to MongoDB: {e}")
        raise e

def create_indexes():
    """Create database indexes for better performance"""
    try:
        # Users collection indexes
        db.users.create_index("email", unique=True)
        
        # Projects collection indexes
        db.projects.create_index([("name", "text"), ("description", "text"), ("idea", "text")])
        db.projects.create_index("category")
        db.projects.create_index("created_at")
        
        # Chat responses collection indexes (for RAG)
        db.chat_responses.create_index([("query", "text"), ("response", "text")])
        db.chat_responses.create_index("created_at")
        db.chat_responses.create_index("usage_count")
        
        # Embeddings collection indexes
        db.project_embeddings.create_index("project_id")
        db.project_embeddings.create_index("domain")
        db.paper_embeddings.create_index("paper_id")
        db.paper_embeddings.create_index("topic")
        
        # Research papers collection indexes
        db.research_papers.create_index([("title", "text"), ("abstract", "text")])
        db.research_papers.create_index("topic")
        db.research_papers.create_index("published_date")
        
        # Chat history collection indexes
        db.chat_history.create_index("user_id")
        db.chat_history.create_index("timestamp")
        
        logger.info("Database indexes created successfully")
        
    except Exception as e:
        logger.warning(f"Index creation warning: {e}")

def get_db():
    """Get database instance"""
    return db

def close_db():
    """Close database connection"""
    global client
    if client:
        client.close()
        logger.info("Database connection closed")