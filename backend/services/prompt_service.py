# from backend.services.gemini_service import gemini_service
# from backend.services.database import get_db
# from backend.config import settings
# import logging
# import json
# import asyncio
# import hashlib
# from datetime import datetime
# from fastapi import HTTPException
# from typing import Optional, List

# logger = logging.getLogger(__name__)

# def generate_prompt_hash(prompt: str, user_id: str) -> str:
#     """Generate a unique hash for the prompt and user combination."""
#     combined = f"{prompt.strip().lower()}:{user_id}"
#     return hashlib.sha256(combined.encode()).hexdigest()

# async def get_cached_response(prompt_hash: str, user_id: str) -> Optional[dict]:
#     """Try to get a cached response for the given prompt hash."""
#     db = await get_db()
#     cached = await db[settings.PROMPT_RESULTS_COLLECTION].find_one({
#         "prompt_hash": prompt_hash,
#         "user_id": user_id
#     })
#     return cached["result"] if cached else None

# async def process_user_prompt(
#     prompt: str,
#     user_id: str,
#     prompt_type: str = "general",
#     use_cache: bool = True
# ) -> dict:
#     try:
#         # Generate hash for the prompt
#         prompt_hash = generate_prompt_hash(prompt, user_id)

#         # Check cache if enabled
#         if use_cache:
#             cached_result = await get_cached_response(prompt_hash, user_id)
#             if cached_result:
#                 cached_result["cached"] = True
#                 return cached_result

#         # Generate new response using Gemini
#         response = await gemini_service.generate_completion(
#             prompt=prompt,
#             temperature=0.7,
#             max_tokens=1024
#         )

#         # Format result
#         result = {
#             "source": "gemini",
#             "data": response["text"],
#             "timestamp": datetime.utcnow().isoformat(),
#             "prompt_type": prompt_type,
#             "cached": False,
#             "model": response.get("model", "gemini-1.5-pro")
#         }

#         try:
#             # Store in database with unique prompt hash
#             db = await get_db()
#             await db[settings.PROMPT_RESULTS_COLLECTION].update_one(
#                 {
#                     "user_id": user_id,
#                     "prompt_hash": prompt_hash
#                 },
#                 {
#                     "$set": {
#                         "prompt": prompt,
#                         "result": result,
#                         "updated_at": datetime.utcnow()
#                     },
#                     "$setOnInsert": {
#                         "created_at": datetime.utcnow()
#                     }
#                 },
#                 upsert=True
#             )
#         except Exception as db_error:
#             logger.error(f"Database error: {str(db_error)}")
#             # Continue even if storage fails
#             pass

#         return result

#     except HTTPException as http_error:
#         # Pass through HTTP exceptions (like rate limits)
#         raise http_error
#     except Exception as e:
#         logger.error(f"Error processing prompt: {str(e)}")
#         raise HTTPException(
#             status_code=500,
#             detail=f"Failed to process prompt: {str(e)}"
#         )

# async def get_user_prompt_history(user_id: str, limit: int = 10) -> List[dict]:
#     """Get user's prompt history from database."""
#     try:
#         db = await get_db()
#         cursor = db[settings.PROMPT_RESULTS_COLLECTION].find(
#             {"user_id": user_id}
#         ).sort("updated_at", -1).limit(limit)

#         history = []
#         async for doc in cursor:
#             history.append({
#                 "prompt": doc.get("prompt", ""),
#                 "result": doc.get("result", {}),
#                 "timestamp": doc.get("updated_at", doc.get("created_at")).isoformat() if doc.get("updated_at") or doc.get("created_at") else None
#             })

#         return history

#     except Exception as e:
#         logger.error(f"Error fetching prompt history: {str(e)}")
#         raise HTTPException(
#             status_code=500,
#             detail=f"Failed to fetch prompt history: {str(e)}"
#         )

# async def init_db_indexes(db):
#     """Initialize database indexes."""
#     await db[settings.PROMPT_RESULTS_COLLECTION].create_index(
#         [("user_id", 1), ("prompt_hash", 1)],
#         unique=True
#     )

# # Ensure indexes are created on startup
# async def main():
#     db = await get_db()
#     await init_db_indexes(db)

#     # Example usage (uncomment and set user_id to test)
#     # user_id = "your_user_id_here"
#     # result = await process_user_prompt("What is Python?", user_id, use_cache=False)
#     # print(result)

# # Uncomment the following line to run the main function when this script is executed directly
# # asyncio.run(main())

from backend.services.gemini_service import gemini_service
from backend.services.database import get_db
from backend.config import settings
import logging
import json
import asyncio
import hashlib
from datetime import datetime
from fastapi import HTTPException
from typing import Optional, List

logger = logging.getLogger(__name__)

def generate_prompt_hash(prompt: str, user_id: str) -> str:
    """Generate a unique hash for the prompt and user combination."""
    combined = f"{prompt.strip().lower()}:{user_id}"
    return hashlib.sha256(combined.encode()).hexdigest()

async def get_cached_response(prompt_hash: str, user_id: str) -> Optional[dict]:
    """Try to get a cached response for the given prompt hash."""
    try:
        db = await get_db()
        cached = await db[settings.PROMPT_RESULTS_COLLECTION].find_one({
            "prompt_hash": prompt_hash,
            "user_id": user_id
        })
        return cached["result"] if cached else None
    except Exception as e:
        logger.error(f"Error retrieving cached response: {str(e)}")
        return None

async def process_user_prompt(
    prompt: str,
    user_id: str,
    prompt_type: str = "general",
    use_cache: bool = True
) -> dict:
    """Process user prompt and return response."""
    try:
        # Generate hash for the prompt
        prompt_hash = generate_prompt_hash(prompt, user_id)

        # Check cache if enabled
        if use_cache:
            cached_result = await get_cached_response(prompt_hash, user_id)
            if cached_result:
                cached_result["cached"] = True
                return cached_result

        # Generate new response using Gemini
        response = await gemini_service.generate_completion(
            prompt=prompt,
            temperature=0.7,
            max_tokens=1024
        )

        # Format result
        result = {
            "source": "gemini",
            "data": response["text"],
            "timestamp": datetime.utcnow().isoformat(),
            "prompt_type": prompt_type,
            "cached": False,
            "model": response.get("model", "gemini-1.5-flash")
        }

        try:
            # Store in database with unique prompt hash
            db = await get_db()
            await db[settings.PROMPT_RESULTS_COLLECTION].update_one(
                {
                    "user_id": user_id,
                    "prompt_hash": prompt_hash
                },
                {
                    "$set": {
                        "prompt": prompt,
                        "result": result,
                        "updated_at": datetime.utcnow()
                    },
                    "$setOnInsert": {
                        "created_at": datetime.utcnow()
                    }
                },
                upsert=True
            )
        except Exception as db_error:
            logger.error(f"Database error: {str(db_error)}")
            # Continue even if storage fails
            pass

        return result

    except HTTPException as http_error:
        # Pass through HTTP exceptions (like rate limits)
        raise http_error
    except Exception as e:
        logger.error(f"Error processing prompt: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to process prompt: {str(e)}"
        )

async def get_user_prompt_history(user_id: str, limit: int = 10) -> List[dict]:
    """Get user's prompt history from database."""
    try:
        db = await get_db()
        cursor = db[settings.PROMPT_RESULTS_COLLECTION].find(
            {"user_id": user_id}
        ).sort("updated_at", -1).limit(limit)

        history = []
        async for doc in cursor:
            history.append({
                "prompt": doc.get("prompt", ""),
                "result": doc.get("result", {}),
                "timestamp": doc.get("updated_at", doc.get("created_at")).isoformat() if doc.get("updated_at") or doc.get("created_at") else None
            })

        return history

    except Exception as e:
        logger.error(f"Error fetching prompt history: {str(e)}")
        raise HTTPException(
            status_code=500,
            detail=f"Failed to fetch prompt history: {str(e)}"
        )

async def delete_prompt_result(user_id: str, prompt_hash: str) -> bool:
    """Delete a specific prompt result for a user."""
    try:
        db = await get_db()
        result = await db[settings.PROMPT_RESULTS_COLLECTION].delete_one({
            "user_id": user_id,
            "prompt_hash": prompt_hash
        })
        return result.deleted_count > 0
    except Exception as e:
        logger.error(f"Error deleting prompt result: {str(e)}")
        return False

async def init_db_indexes(db):
    """Initialize database indexes."""
    try:
        await db[settings.PROMPT_RESULTS_COLLECTION].create_index(
            [("user_id", 1), ("prompt_hash", 1)],
            unique=True
        )
        logger.info("Prompt results indexes created/verified")
    except Exception as e:
        logger.error(f"Error creating indexes: {str(e)}")