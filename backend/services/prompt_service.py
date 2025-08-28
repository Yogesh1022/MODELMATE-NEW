

# import logging
# import json
# from datetime import datetime
# from typing import Dict, Any, List, Optional
# from pydantic import BaseModel, Field
# from fastapi import HTTPException
# from bson import ObjectId

# # Import the vector service we created
# # from backend.services import vector_service
# from backend.services.database import get_prompt_results_collection
# from backend.services.llm_router import call_together_ai
# from backend.config import settings
# from . import vector_service

# logger = logging.getLogger(__name__)

# # --- Pydantic Models for Structured Data ---
# # These models define the exact JSON structure you want the LLM to generate.

# class DiagramsModel(BaseModel):
#     class_diagram: Optional[str] = Field(None, alias="class")
#     sequence_diagram: Optional[str] = Field(None, alias="sequence")
#     usecase_diagram: Optional[str] = Field(None, alias="usecase")
#     er_diagram: Optional[str] = Field(None, alias="er")
#     flowchart: Optional[str] = Field(None, alias="flowchart")
#     workflow: Optional[str] = None

# class ProjectDataModel(BaseModel):
#     project_id: str
#     title: str
#     combined_prompt: str
#     features: List[str]
#     diagrams: DiagramsModel
#     technologies: List[str]
#     methodology: str
#     objectives: List[str]
#     timeline: str
#     cost_estimate: Optional[float] = None
#     user_id: str # To associate the record with a user
#     prompt_hash: str  # Add prompt_hash field to model
#     timestamp: datetime = Field(default_factory=datetime.utcnow)

# # --- Global FAISS Index ---
# # Load the vector search index when the application starts for efficiency.
# faiss_index = vector_service.load_or_create_index()


# # --- Main Service Function ---

# async def process_user_prompt(prompt: str, user_id: str) -> Dict[str, Any]:
#     """
#     Handles user prompts using semantic search first. If no relevant result is found,
#     it queries the LLM to generate structured data, adds it to the search index,
#     and saves it to the database.
#     """
#     collection = await get_prompt_results_collection()
#     logger.info(f"Processing prompt for user {user_id}: '{prompt[:50]}...'")

#     # Compute prompt_hash for the prompt
#     prompt_hash = vector_service.hash_prompt(prompt)

#     # Step 1: Perform a semantic search on the FAISS index.
#     # We define a similarity threshold to decide if a result is relevant enough.
#     SIMILARITY_THRESHOLD = 2.0 # Lower is more similar. Adjust based on testing.
    
#     score, document_id = vector_service.search_index(faiss_index, prompt)

#     if document_id and score is not None and score < SIMILARITY_THRESHOLD:
#         logger.info(f"Semantic search hit with score {score}. Fetching from DB.")
#         existing_project = await collection.find_one({"_id": ObjectId(document_id)})
#         if existing_project:
#             existing_project["_id"] = str(existing_project["_id"])
#             existing_project["timestamp"] = existing_project["timestamp"].isoformat()
#             return {
#                 "source": "database_vector_search",
#                 "data": existing_project
#             }

#     # Step 2: If no relevant project is found, call the LLM to generate a new one.
#     logger.info("No relevant result from semantic search. Querying LLM.")
    
#     # This is a carefully crafted prompt to instruct the LLM to return valid JSON.
#     system_prompt = f"""
#     You are an expert software project analyst. Your task is to take a user's project idea
#     and generate a detailed project plan as a single, valid JSON object. Do not add any
#     introductory text, explanations, or markdown formatting around the JSON.

#     The JSON object must strictly follow this Pydantic schema:
#     {ProjectDataModel.model_json_schema()}

#     Based on the user's request, generate all required diagrams as PlantUML code.
#     Come up with a plausible timeline, methodology, and objectives.
#     The project_id should be a unique slug based on the title.
#     """

#     try:
#         llm_response_str = await call_together_ai(system_prompt, prompt)
        
#         # Step 3: Parse and validate the LLM's JSON output.
#         llm_json = json.loads(llm_response_str)
#         llm_json['user_id'] = user_id # Add the current user's ID
#         llm_json['prompt_hash'] = prompt_hash  # Add prompt_hash to the data
        
#         validated_data = ProjectDataModel.model_validate(llm_json)
        
#         # Step 4: Save the new, validated data to MongoDB.
#         new_project_doc = validated_data.model_dump(by_alias=True)
#         result = await collection.insert_one(new_project_doc)
#         new_id = str(result.inserted_id)
#         logger.info(f"Successfully stored new project with ID: {new_id}")

#         # Step 5: Add the new document to the FAISS index for future searches.
#         vector_service.add_to_index(faiss_index, new_id, validated_data.combined_prompt)

#         # Prepare the document for the final JSON response
#         new_project_doc["_id"] = new_id
#         new_project_doc["timestamp"] = new_project_doc["timestamp"].isoformat()

#         return {
#             "source": "llm",
#             "data": new_project_doc
#         }

#     except json.JSONDecodeError:
#         logger.error("LLM did not return valid JSON.")
#         raise HTTPException(status_code=500, detail="Failed to parse project data from AI response.")
#     except Exception as e:
#         logger.error(f"An error occurred during LLM processing or DB insertion: {e}", exc_info=True)
#         raise HTTPException(status_code=500, detail="An error occurred while generating the project plan.")


import logging
import json
from datetime import datetime
from typing import Dict, Any, List, Optional
from pydantic import BaseModel, Field
from fastapi import HTTPException
from bson import ObjectId

# Import the new vector service
from . import vector_service
from backend.services.database import get_prompt_results_collection
from backend.services.llm_router import call_together_ai
from backend.config import settings

logger = logging.getLogger(__name__)

# --- Pydantic Models (Unchanged) ---
class DiagramsModel(BaseModel):
    class_diagram: Optional[str] = Field(None, alias="class")
    sequence_diagram: Optional[str] = Field(None, alias="sequence")
    usecase_diagram: Optional[str] = Field(None, alias="usecase")
    er_diagram: Optional[str] = Field(None, alias="er")
    flowchart: Optional[str] = Field(None, alias="flowchart")
    workflow: Optional[str] = None

class ProjectDataModel(BaseModel):
    project_id: str
    title: str
    combined_prompt: str
    features: List[str]
    diagrams: DiagramsModel
    technologies: List[str]
    methodology: str
    objectives: List[str]
    timeline: str
    cost_estimate: Optional[float] = None
    user_id: str
    prompt_hash: str  # Add prompt_hash field to model
    timestamp: datetime = Field(default_factory=datetime.utcnow)


# --- Global FAISS Index ---
# Removed faiss_index since embeddings are stored in MongoDB now


# --- Main Service Function ---

async def process_user_prompt(prompt: str, user_id: str) -> Dict[str, Any]:
    """
    Handles prompts using semantic search first. If no relevant result is found,
    it queries the LLM to generate structured data, adds it to the search index,
    and saves it to the database.
    """
    collection = await get_prompt_results_collection()
    logger.info(f"Processing prompt for user {user_id}: '{prompt[:50]}...'")

    # ✅ FIX: Lower the similarity threshold to be much stricter.
    # This will reject poor matches and force the LLM to generate new, relevant content.
    # For L2 distance with normalized vectors, a lower score is a better match.
    SIMILARITY_THRESHOLD = 0.7 
    
    score, document_id = await vector_service.search_index(prompt, top_k=1)

    if document_id and score is not None and score > SIMILARITY_THRESHOLD:
        logger.info(f"Semantic search hit with score {score}. Fetching from DB.")
        existing_project = await collection.find_one({"_id": ObjectId(document_id)})
        if existing_project:
            existing_project["_id"] = str(existing_project["_id"])
            existing_project["timestamp"] = existing_project["timestamp"].isoformat()
            return {
                "source": "database_vector_search",
                "data": existing_project
            }

    # If no relevant project is found, call the LLM to generate one.
    logger.info(f"No relevant result from semantic search (score: {score}). Querying LLM.")
    
    system_prompt = f"""
    You are an expert software project analyst. Your task is to take a user's project idea
    and generate a detailed project plan as a single, valid JSON object. Do not add any
    introductory text, explanations, or markdown formatting around the JSON.

    The JSON object must strictly follow this Pydantic schema:
    {ProjectDataModel.model_json_schema()}

    Based on the user's request, generate all required diagrams as PlantUML code.
    Come up with a plausible timeline, methodology, and objectives.
    The project_id should be a unique slug based on the title.
    """

    try:
        llm_response_str = await call_together_ai(system_prompt, prompt)
        import json
        # Attempt to fix JSON decode error by cleaning the response string
        try:
            llm_json = json.loads(llm_response_str)
        except json.JSONDecodeError:
            # Try to fix common issues like trailing commas, incomplete JSON, control characters, and extra data
            import re
            cleaned_str = re.sub(r',\s*}', '}', llm_response_str)
            cleaned_str = re.sub(r',\s*]', ']', cleaned_str)
            # Remove invalid control characters
            cleaned_str = re.sub(r'[\x00-\x1f\x7f]', '', cleaned_str)
            # Remove extra data after the first JSON object
            try:
                decoder = json.JSONDecoder()
                obj, idx = decoder.raw_decode(cleaned_str)
                cleaned_str = cleaned_str[:idx]
            except Exception:
                pass
            llm_json = json.loads(cleaned_str)
        llm_json['user_id'] = user_id

        # Remove prompt_hash from LLM response if present to avoid null overwrite
        if 'prompt_hash' in llm_json:
            llm_json.pop('prompt_hash')

        # Fix: Ensure prompt_hash is generated and not None
        prompt_hash = vector_service.hash_prompt(prompt)
        if not prompt_hash:
            prompt_hash = "default_hash_value"  # fallback to a default or generate differently
        llm_json['prompt_hash'] = prompt_hash
        
        validated_data = ProjectDataModel.model_validate(llm_json)
        
        new_project_doc = validated_data.model_dump(by_alias=True)
        result = await collection.insert_one(new_project_doc)
        new_id = str(result.inserted_id)
        logger.info(f"Successfully stored new project with ID: {new_id}")

        await vector_service.add_to_index(new_id, validated_data.combined_prompt)

        new_project_doc["_id"] = new_id
        new_project_doc["timestamp"] = new_project_doc["timestamp"].isoformat()

        return {
            "source": "llm",
            "data": new_project_doc
        }

    except Exception as e:
        logger.error(f"An error occurred during LLM processing: {e}", exc_info=True)
        raise HTTPException(status_code=500, detail="An error occurred while generating the project plan.")
