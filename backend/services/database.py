# import logging
# from motor.motor_asyncio import AsyncIOMotorClient
# from pymongo.errors import DuplicateKeyError, OperationFailure

# from backend.config import settings

# logger = logging.getLogger(__name__)

# # Global database client
# _client = None
# _db = None

# async def get_client():
#     """Get MongoDB client singleton."""
#     global _client
#     if _client is None:
#         _client = AsyncIOMotorClient(settings.MONGODB_URL)
#     return _client

# async def get_db():
#     """Get MongoDB database connection"""
#     try:
#         client = AsyncIOMotorClient(settings.MONGODB_URL)
#         db = client[settings.DB_NAME]
#         logger.info("MongoDB connection successful")
#         return db
#     except Exception as e:
#         logger.error(f"MongoDB connection error: {str(e)}")
#         raise

# async def get_collection(collection_name: str):
#     """Get collection from database."""
#     db = await get_db()
#     return db[collection_name]

# async def initialize_database():
#     """Initialize database indexes and collections."""
#     try:
#         db = await get_db()

#         # Test connection
#         await db.command("ping")
#         logger.info("MongoDB connection successful")

#         # User collection indexes
#         try:
#             await db.users.create_index("email", unique=True)
#             logger.info("User email index created/verified")
#         except OperationFailure as e:
#             if "already exists" not in str(e):
#                 logger.warning(f"User index creation failed: {str(e)}")

#         # OTP records indexes
#         try:
#             await db.otp_records.create_index([
#                 ("email", 1),
#                 ("expires_at", 1)
#             ])
#             # Auto-delete expired OTP records
#             await db.otp_records.create_index(
#                 "expires_at",
#                 expireAfterSeconds=600  # 10 minutes
#             )
#             logger.info("OTP records indexes created/verified")
#         except OperationFailure as e:
#             if "already exists" not in str(e):
#                 logger.warning(f"OTP index creation failed: {str(e)}")

#         # Prompt results indexes
#         try:
#             await db.prompt_results.create_index([
#                 ("user_id", 1),
#                 ("prompt_hash", 1)
#             ], unique=True, name="user_prompt_hash_unique")
#             logger.info("Prompt results indexes created/verified")
#         except OperationFailure as e:
#             if "already exists" not in str(e):
#                 logger.warning(f"Prompt results index creation failed: {str(e)}")

#         logger.info("Database initialization completed successfully")

#     except Exception as e:
#         logger.error(f"Database initialization failed: {str(e)}")
#         # Don't raise the error, let the app start but log the issue
#         pass

# async def close_db_connection():
#     """Close database connection."""
#     global _client, _db
#     if _client:
#         _client.close()
#         _client = None
#         _db = None
#         logger.info("Database connection closed")
import logging
from motor.motor_asyncio import AsyncIOMotorClient
from pymongo.errors import DuplicateKeyError, OperationFailure
from backend.config import settings

logger = logging.getLogger(__name__)

# Global database client
_client = None
_db = None

async def get_client():
    """Get MongoDB client singleton."""
    global _client
    if _client is None:
        # Use MONGO_URI as primary, MONGODB_URL as fallback
        mongo_url = getattr(settings, 'MONGO_URI', None) or getattr(settings, 'MONGODB_URL', None)
        if not mongo_url:
            raise ValueError("No MongoDB URL configured")
        _client = AsyncIOMotorClient(mongo_url)
    return _client

async def get_db():
    """Get MongoDB database connection"""
    try:
        global _db
        if _db is None:
            client = await get_client()
            # Use MONGO_DB_NAME as primary, DB_NAME as fallback
            db_name = getattr(settings, 'MONGO_DB_NAME', None) or getattr(settings, 'DB_NAME', None)
            if not db_name:
                raise ValueError("No database name configured")
            _db = client[db_name]
        
        # Test connection
        await _db.command("ping")
        logger.info("MongoDB connection successful")
        return _db
    except Exception as e:
        logger.error(f"MongoDB connection error: {str(e)}")
        raise

async def get_collection(collection_name: str):
    """Get collection from database."""
    db = await get_db()
    return db[collection_name]

async def initialize_database():
    """Initialize database indexes and collections."""
    try:
        db = await get_db()

        # Test connection
        await db.command("ping")
        logger.info("MongoDB connection successful")

        # User collection indexes
        try:
            await db.users.create_index("email", unique=True)
            logger.info("User email index created/verified")
        except OperationFailure as e:
            if "already exists" not in str(e):
                logger.warning(f"User index creation failed: {str(e)}")

        # OTP records indexes
        try:
            await db.otp_records.create_index([
                ("email", 1),
                ("expires_at", 1)
            ])
            # Auto-delete expired OTP records
            await db.otp_records.create_index(
                "expires_at",
                expireAfterSeconds=600  # 10 minutes
            )
            logger.info("OTP records indexes created/verified")
        except OperationFailure as e:
            if "already exists" not in str(e):
                logger.warning(f"OTP index creation failed: {str(e)}")

        # Prompt results indexes
        try:
            await db.prompt_results.create_index([
                ("user_id", 1),
                ("prompt_hash", 1)
            ], unique=True, name="user_prompt_hash_unique")
            logger.info("Prompt results indexes created/verified")
        except OperationFailure as e:
            if "already exists" not in str(e):
                logger.warning(f"Prompt results index creation failed: {str(e)}")

        logger.info("Database initialization completed successfully")

    except Exception as e:
        logger.error(f"Database initialization failed: {str(e)}")
        # Don't raise the error, let the app start but log the issue
        pass

async def close_db_connection():
    """Close database connection."""
    global _client, _db
    if _client:
        _client.close()
        _client = None
        _db = None
        logger.info("Database connection closed")