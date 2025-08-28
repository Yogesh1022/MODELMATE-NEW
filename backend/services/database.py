# # backend/services/database.py
# from motor.motor_asyncio import AsyncIOMotorClient
# from backend.config import settings


# # ✅ Async MongoDB client using Motor with settings
# client = AsyncIOMotorClient(settings.MONGO_URI)
# db = client[settings.MONGO_DB_NAME]

# # Optional debug print
# print(f"✅ Connected to MongoDB: {db.name}")

# async def get_db():
#     """Yield the database instance for dependency injection."""
#     yield db

# async def get_collection(collection_name: str):
#     """Get a specific collection from the database."""
#     return db[collection_name]

# from motor.motor_asyncio import AsyncIOMotorClient
# from backend.config import settings
# import logging

# logger = logging.getLogger(__name__)

# # Async MongoDB client using Motor with settings
# client = AsyncIOMotorClient(settings.MONGO_URI)
# db = client[settings.MONGO_DB_NAME]

# # Optional debug print
# print(f"✅ Connected to MongoDB: {db.name}")

# async def get_db():
#     """Yield the database instance for dependency injection."""
#     return db

# async def get_collection(collection_name: str):
#     """Get a specific collection from the database."""
#     return db[collection_name]

# # NEW: Helper for prompt results collection
# async def get_prompt_results_collection():
#     """Get the prompt results collection."""
#     return db[settings.PROMPT_RESULTS_COLLECTION]

# # NEW: Helper for OTP collection
# async def get_otp_collection():
#     """Get the OTP collection."""
#     return db[settings.OTP_COLLECTION]

# # NEW: Initialize database indexes
# async def initialize_database():
#     """Initialize database collections and indexes."""
#     try:
#         # Create index for prompt results (user_id + prompt_hash)
#         prompt_collection = await get_prompt_results_collection()
#         await prompt_collection.create_index([("user_id", 1), ("prompt_hash", 1)], unique=True)
        
#         # Create index for OTP collection (email + expiry)
#         otp_collection = await get_otp_collection()
#         await otp_collection.create_index([("email", 1)], unique=False)
#         await otp_collection.create_index([("created_at", 1)], expireAfterSeconds=settings.OTP_TTL)
        
#         logger.info("Database indexes created successfully")
#     except Exception as e:
#         logger.error(f"Error creating database indexes: {str(e)}")


# from motor.motor_asyncio import AsyncIOMotorClient
# from backend.config import settings
# import logging

# logger = logging.getLogger(__name__)

# # Async MongoDB client using Motor with settings
# client = AsyncIOMotorClient(settings.MONGO_URI)
# db = client[settings.MONGO_DB_NAME]

# # Optional debug print
# print(f"✅ Connected to MongoDB: {db.name}")

# async def get_db():
#     """Yield the database instance for dependency injection."""
#     return db

# async def get_collection(collection_name: str):
#     """Get a specific collection from the database."""
#     return db[collection_name]

# # Helper for prompt results collection
# async def get_prompt_results_collection():
#     """Get the prompt results collection."""
#     return db[settings.PROMPT_RESULTS_COLLECTION]

# # Helper for OTP collection
# async def get_otp_collection():
#     """Get the OTP collection."""
#     return db[settings.OTP_COLLECTION]

# # Initialize database indexes on application startup
# async def initialize_database():
#     """Initialize database collections and indexes."""
#     try:
#         # --- Prompt Results Collection ---
#         prompt_collection = await get_prompt_results_collection()
        
#         # ✅ NEW: Create a text index for flexible searching on title and prompt fields.
#         # This is essential for the new prompt_service logic to perform text searches.
#         await prompt_collection.create_index(
#             [("title", "text"), ("combined_prompt", "text")],
#             name="project_text_index"
#         )
#         logger.info("Text index on prompt_results collection created/verified.")

#         # --- OTP Collection ---
#         otp_collection = await get_otp_collection()
#         await otp_collection.create_index([("email", 1)], unique=False)
#         await otp_collection.create_index([("created_at", 1)], expireAfterSeconds=settings.OTP_TTL)
#         logger.info("Indexes on otp_records collection created/verified.")
        
#     except Exception as e:
#         logger.error(f"Error creating database indexes: {str(e)}")
# import logging
# from motor.motor_asyncio import AsyncIOMotorClient
# from backend.config import settings

# logger = logging.getLogger(__name__)

# # --- Database Connection ---
# client = AsyncIOMotorClient(settings.MONGO_URI)
# db = client[settings.MONGO_DB_NAME]
# print(f"✅ Connected to MongoDB: {db.name}")

# # --- Collection Helpers ---

# # ✅ FIX: Added the missing get_db function back.
# async def get_db():
#     """Yield the database instance for dependency injection."""
#     return db

# # ✅ FIX: Added the missing get_collection function back.
# async def get_collection(collection_name: str):
#     """Get a specific collection from the database."""
#     return db[collection_name]

# async def get_prompt_results_collection():
#     """Gets the prompt_results collection."""
#     return db[settings.PROMPT_RESULTS_COLLECTION]

# async def get_otp_collection():
#     """Gets the OTP collection."""
#     return db[settings.OTP_COLLECTION]

# # --- Database Initialization ---
# async def initialize_database():
#     """
#     Initializes database collections and creates necessary indexes.
#     This function runs once when the application starts.
#     """
#     try:
#         # --- Prompt Results Collection ---
#         prompt_collection = await get_prompt_results_collection()
        
#         # Create a text index on 'title' and 'combined_prompt'.
#         # This allows for efficient keyword-based searching.
#         # Drop existing conflicting index if it exists
#         existing_indexes = await prompt_collection.index_information()
#         if "project_text_index" in existing_indexes:
#             await prompt_collection.drop_index("project_text_index")
#             logger.info("Dropped existing index 'project_text_index' to avoid conflict.")

#         await prompt_collection.create_index(
#             [("title", "text"), ("combined_prompt", "text")],
#             name="text_search_index"
#         )
#         logger.info("Text index on prompt_results collection created/verified.")

#         # --- OTP Collection ---
#         otp_collection = await get_otp_collection()
#         # Create an index to automatically delete OTP records after they expire.
#         await otp_collection.create_index(
#             [("created_at", 1)],
#             expireAfterSeconds=settings.OTP_TTL
#         )
#         logger.info("Indexes on otp_records collection created/verified.")

#     except Exception as e:
#         logger.error(f"Error creating database indexes: {str(e)}")



# import logging
# from motor.motor_asyncio import AsyncIOMotorClient
# from backend.config import settings

# logger = logging.getLogger(__name__)

# # --- Database Connection ---
# client = AsyncIOMotorClient(settings.MONGO_URI)
# db = client[settings.MONGO_DB_NAME]
# print(f"✅ Connected to MongoDB: {db.name}")

# # --- Collection Helpers ---

# # ✅ FIX: Added the missing get_db function back.
# async def get_db():
#     """Yield the database instance for dependency injection."""
#     return db

# # ✅ FIX: Added the missing get_collection function back.
# async def get_collection(collection_name: str):
#     """Get a specific collection from the database."""
#     return db[collection_name]

# async def get_prompt_results_collection():
#     """Gets the prompt_results collection."""
#     return db[settings.PROMPT_RESULTS_COLLECTION]

# async def get_otp_collection():
#     """Gets the OTP collection."""
#     return db[settings.OTP_COLLECTION]

# # --- Database Initialization ---
# async def initialize_database():
#     """
#     Initializes database collections and creates necessary indexes.
#     This function runs once when the application starts.
#     """
#     try:
#         # --- Prompt Results Collection ---
#         prompt_collection = await get_prompt_results_collection()
        
#         # Create a text index on 'title' and 'combined_prompt'.
#         # This allows for efficient keyword-based searching.
#         await prompt_collection.create_index(
#             [("title", "text"), ("combined_prompt", "text")],
#             name="text_search_index"
#         )
#         logger.info("Text index on prompt_results collection created/verified.")

#         # --- OTP Collection ---
#         otp_collection = await get_otp_collection()
#         # Create an index to automatically delete OTP records after they expire.
#         await otp_collection.create_index(
#             [("created_at", 1)],
#             expireAfterSeconds=settings.OTP_TTL
#         )
#         logger.info("Indexes on otp_records collection created/verified.")

#     except Exception as e:
#         logger.error(f"Error creating database indexes: {str(e)}")

import logging
from motor.motor_asyncio import AsyncIOMotorClient
from backend.config import settings

logger = logging.getLogger(__name__)

# --- Database Connection ---
client = AsyncIOMotorClient(settings.MONGO_URI)
db = client[settings.MONGO_DB_NAME]
print(f"✅ Connected to MongoDB: {db.name}")

# --- Collection Helpers ---

async def get_db():
    """Yield the database instance for dependency injection."""
    return db

async def get_collection(collection_name: str):
    """Get a specific collection from the database."""
    return db[collection_name]

async def get_prompt_results_collection():
    """Gets the prompt_results collection."""
    return db[settings.PROMPT_RESULTS_COLLECTION]

async def get_otp_collection():
    """Gets the OTP collection."""
    return db[settings.OTP_COLLECTION]

# --- Database Initialization ---
async def initialize_database():
    """
    Initializes database collections and creates necessary indexes.
    This function runs once when the application starts.
    """
    try:
        # --- Prompt Results Collection ---
        prompt_collection = await get_prompt_results_collection()
        
        # ✅ FIX: The old unique index on (user_id, prompt_hash) has been removed
        # as it is no longer needed by the vector search system.
        
        # Create a new text index on 'title' and 'combined_prompt'.
        # This allows for efficient keyword-based searching.
        await prompt_collection.create_index(
            [("title", "text"), ("combined_prompt", "text")],
            name="text_search_index"
        )
        logger.info("Text index on prompt_results collection created/verified.")

        # --- OTP Collection ---
        otp_collection = await get_otp_collection()
        # Create an index to automatically delete OTP records after they expire.
        await otp_collection.create_index(
            [("created_at", 1)],
            expireAfterSeconds=settings.OTP_TTL
        )
        logger.info("Indexes on otp_records collection created/verified.")

    except Exception as e:
        logger.error(f"Error creating database indexes: {str(e)}")

