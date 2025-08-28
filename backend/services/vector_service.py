import logging
import numpy as np
import hashlib
from typing import Optional, Tuple
from sentence_transformers import SentenceTransformer
from motor.motor_asyncio import AsyncIOMotorClient
from backend.config import settings
from bson import ObjectId

logger = logging.getLogger(__name__)

# --- Configuration ---
MODEL_NAME = 'all-mpnet-base-v2'
DIMENSION = 768  # Embedding dimension for 'all-mpnet-base-v2' model.

# --- Initialization ---
try:
    logger.info(f"Loading sentence transformer model: {MODEL_NAME}...")
    model = SentenceTransformer(MODEL_NAME)
    logger.info("Sentence transformer model loaded successfully.")
except Exception as e:
    logger.error(f"Failed to load sentence transformer model: {e}", exc_info=True)
    model = None

# --- MongoDB Setup ---
client = AsyncIOMotorClient(settings.MONGO_URI)
db = client[settings.MONGO_DB_NAME]
embedding_collection = db['embeddings']  # Fallback to default collection name 'embeddings'

async def get_embedding(text: str) -> Optional[np.ndarray]:
    """Generates a vector embedding for the given text."""
    if model is None:
        logger.error("Embedding model is not available.")
        return None
    try:
        return model.encode(text, convert_to_numpy=True)
    except Exception as e:
        logger.error(f"Error generating embedding: {e}", exc_info=True)
        return None

async def save_embedding(mongo_id: str, embedding: np.ndarray):
    """Save the embedding vector to MongoDB."""
    try:
        embedding_list = embedding.tolist()
        await embedding_collection.update_one(
            {"_id": ObjectId(mongo_id)},
            {"$set": {"embedding": embedding_list}},
            upsert=True
        )
        logger.info(f"Saved embedding for document {mongo_id} in MongoDB.")
    except Exception as e:
        logger.error(f"Failed to save embedding for {mongo_id}: {e}", exc_info=True)

async def add_to_index(mongo_id: str, text: str):
    """
    Generates an embedding for the text and saves it to MongoDB.
    """
    embedding = await get_embedding(text)
    if embedding is not None:
        await save_embedding(mongo_id, embedding)

async def search_index(query: str, top_k: int = 1) -> Tuple[Optional[float], Optional[str]]:
    """
    Improved search using approximate nearest neighbor with Faiss in-memory index for better performance.
    This requires loading all embeddings into a Faiss index on startup or periodically.
    """
    import faiss

    if model is None:
        logger.error("Embedding model is not available.")
        return None, None

    query_embedding = await get_embedding(query)
    if query_embedding is None:
        return None, None

    try:
        # Load all embeddings and IDs from MongoDB
        cursor = embedding_collection.find({})
        embeddings = []
        ids = []
        async for doc in cursor:
            emb = doc.get("embedding", [])
            if not emb:
                continue
            embeddings.append(emb)
            ids.append(int(str(doc["_id"].binary.hex()), 16) if hasattr(doc["_id"], "binary") else int(str(doc["_id"]), 16))

        if not embeddings:
            logger.info("No embeddings found in MongoDB for search.")
            return None, None

        embeddings_np = np.array(embeddings).astype('float32')
        dimension = embeddings_np.shape[1]

        # Normalize embeddings before adding to index for cosine similarity
        faiss.normalize_L2(embeddings_np)
        # Build Faiss index
        index = faiss.IndexFlatIP(dimension)  # Inner product for cosine similarity if vectors are normalized
        index.add(embeddings_np)

        # Normalize query embedding
        query_norm = query_embedding / np.linalg.norm(query_embedding)
        query_norm = query_norm.astype('float32').reshape(1, -1)

        # Search top_k nearest neighbors
        distances, indices = index.search(query_norm, top_k)

        if len(indices[0]) == 0:
            return None, None

        best_idx = indices[0][0]
        best_score = distances[0][0]
        best_id = ids[best_idx]

        # Convert back to string ID if needed
        best_id_str = format(best_id, 'x')

        logger.info(f"Found best match in Faiss index with ID {best_id_str} and similarity {best_score}.")
        return best_score, best_id_str

    except Exception as e:
        logger.error(f"Error during Faiss embedding search: {e}", exc_info=True)
        return None, None

def hash_prompt(text: str) -> str:
    """
    Generates a SHA256 hash of the input text.
    """
    return hashlib.sha256(text.encode('utf-8')).hexdigest()
