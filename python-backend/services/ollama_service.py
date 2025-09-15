import requests
import json
import logging
import numpy as np
from typing import List, Dict, Any, Optional
from config.database import get_db
from datetime import datetime

logger = logging.getLogger(__name__)

class OllamaService:
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.chat_model = "gemma2:2b"
        self.embedding_model = "bge-m3"
        self.similarity_threshold = 0.8
        
    async def chat(self, messages: List[Dict[str, str]], model: Optional[str] = None, context: Optional[str] = None) -> str:
        """Send chat request to Ollama"""
        try:
            url = f"{self.base_url}/api/chat"
            
            if isinstance(messages, str):
                messages = [{"role": "user", "content": messages}]
            
            if context:
                system_message = {"role": "system", "content": context}
                messages.insert(0, system_message)
            
            payload = {
                "model": model or self.chat_model,
                "messages": messages,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "num_ctx": 4096
                }
            }
            
            response = requests.post(url, json=payload, timeout=60)
            response.raise_for_status()
            
            result = response.json()
            if 'message' in result and 'content' in result['message']:
                return result['message']['content']
            else:
                raise ValueError("Invalid response format from Ollama")
                
        except requests.exceptions.ConnectionError:
            logger.error("Cannot connect to Ollama server")
            raise Exception("Ollama server is not running. Please start Ollama and ensure the model is available.")
        except requests.exceptions.Timeout:
            logger.error("Ollama request timeout")
            raise Exception("Request to Ollama timed out")
        except Exception as e:
            logger.error(f"Ollama chat error: {e}")
            raise Exception(f"Chat request failed: {str(e)}")
# #             raise Exception(f"Chat request failed: {str(e)}")
    
#         try:
#             # Try to parse as JSON
#             result = json.loads(response)
#             return result
#         except json.JSONDecodeError:
#             # If not JSON, create structured response
#             return {
#                 "summary": response,
#                 "key_points": [],
#                 "references": []
#             }
    
#     async def search(self, query: str, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
#         """Search functionality with dataset integration"""
#         try:
#             # Search in multiple collections
#             db = get_db()
#             results = []
            
#             collections_to_search = ["chat_responses", "projects", "research_papers"]
            
#             for collection_name in collections_to_search:
#                 if collection_name in db.list_collection_names():
#                     collection = db[collection_name]
                    
#                     # Text search
#                     search_results = collection.find(
#                         {"$text": {"$search": query}},
#                         {"score": {"$meta": "textScore"}}
#                     ).sort([("score", {"$meta": "textScore"})]).limit(5)
                    
#                     for result in search_results:
#                         results.append({
#                             "collection": collection_name,
#                             "data": result,
#                             "score": result.get("score", 0)
#                         })
            
#             # Sort by relevance score
#             results.sort(key=lambda x: x["score"], reverse=True)
            
#             return results[:10]  # Return top 10 results
            
#         except Exception as e:
#             logger.error(f"Search error: {e}")
#             return []
    
#     def check_health(self) -> bool:
#         """Check if Ollama server is running"""
#         try:
#             response = requests.get(f"{self.base_url}/api/tags", timeout=5)
#             return response.status_code == 200
#         except:
#             return False

# # Global Ollama service instance
# ollama_service = OllamaService()


import requests
import json
import logging
import numpy as np
from typing import List, Dict, Any, Optional
from config.database import get_db
from datetime import datetime

logger = logging.getLogger(__name__)

class OllamaService:
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url
        self.chat_model = "gemma2:2b"
        self.embedding_model = "bge-m3"
        self.similarity_threshold = 0.8
        
    async def search_in_dataset(self, query: str, collection: str = "chat_responses") -> Optional[Dict]:
        """Search for similar queries in the dataset using embeddings"""
        try:
            db = get_db()
            if not db:
                return None
                
            collection_obj = db[collection]
            
            # Generate embedding for the query
            query_embedding = await self.generate_embedding(query)
            
            # Simple text search first (fallback if embedding search fails)
            text_results = list(collection_obj.find(
                {"query": {"$regex": query, "$options": "i"}},
                {"query": 1, "response": 1, "usage_count": 1}
            ).limit(1))
            
            if text_results:
                logger.info(f"Found similar query in dataset via text search")
                return text_results[0]
            
            return None
            
        except Exception as e:
            logger.error(f"Error searching dataset: {e}")
            return None
    
    async def save_to_dataset(self, query: str, response: str, collection: str = "chat_responses"):
        """Save query, response, and embedding to dataset"""
        try:
            db = get_db()
            if not db:
                return
                
            collection_obj = db[collection]
            
            # Generate embedding for the query
            try:
                embedding = await self.generate_embedding(query)
            except:
                embedding = []  # Fallback if embedding fails
            
            document = {
                "query": query,
                "response": response,
                "embedding": embedding,
                "created_at": datetime.utcnow(),
                "usage_count": 1
            }
            
            collection_obj.insert_one(document)
            logger.info(f"Saved query and response to dataset: {collection}")
            
        except Exception as e:
            logger.error(f"Error saving to dataset: {e}")
    
    async def update_usage_count(self, document_id: str, collection: str = "chat_responses"):
        """Update usage count for a dataset entry"""
        try:
            db = get_db()
            if not db:
                return
                
            collection_obj = db[collection]
            
            collection_obj.update_one(
                {"_id": document_id},
                {"$inc": {"usage_count": 1}}
            )
            
        except Exception as e:
            logger.error(f"Error updating usage count: {e}")
    
    async def chat_with_fallback(self, messages: List[Dict[str, str]], context: Optional[str] = None) -> str:
        """Chat with dataset search fallback to Ollama"""
        try:
            # Extract the latest user message for searching
            user_message = ""
            for msg in reversed(messages):
                if msg["role"] == "user":
                    user_message = msg["content"]
                    break
            
            if not user_message:
                raise ValueError("No user message found")
            
            # First, search in dataset
            dataset_result = await self.search_in_dataset(user_message)
            
            if dataset_result:
                # Update usage count
                await self.update_usage_count(dataset_result["_id"])
                return dataset_result["response"]
            
            # If not found in dataset, use Ollama
            response = await self.chat(messages, context=context)
            
            # Save to dataset for future use
            await self.save_to_dataset(user_message, response)
            
            return response
            
        except Exception as e:
            logger.error(f"Chat with fallback error: {e}")
            raise
    
    async def chat(self, messages: List[Dict[str, str]], model: Optional[str] = None, context: Optional[str] = None) -> str:
        """Send chat request to Ollama"""
        try:
            url = f"{self.base_url}/api/chat"
            
            # Prepare messages format
            if isinstance(messages, str):
                messages = [{"role": "user", "content": messages}]
            
            # Add context if provided
            if context:
                system_message = {"role": "system", "content": context}
                messages.insert(0, system_message)
            
            payload = {
                "model": model or self.chat_model,
                "messages": messages,
                "stream": False,
                "options": {
                    "temperature": 0.7,
                    "top_p": 0.9,
                    "num_ctx": 4096
                }
            }
            
            response = requests.post(url, json=payload, timeout=60)
            response.raise_for_status()
            
            result = response.json()
            if 'message' in result and 'content' in result['message']:
                return result['message']['content']
            else:
                raise ValueError("Invalid response format from Ollama")
                
        except requests.exceptions.ConnectionError:
            logger.error("Cannot connect to Ollama server")
            raise Exception("Ollama server is not running. Please start Ollama and ensure the model is available.")
        except requests.exceptions.Timeout:
            logger.error("Ollama request timeout")
            raise Exception("Request to Ollama timed out")
        except Exception as e:
            logger.error(f"Ollama chat error: {e}")
            raise Exception(f"Chat request failed: {str(e)}")
    
    async def generate_embedding(self, text: str) -> List[float]:
        """Generate embedding for text using Ollama"""
        try:
            url = f"{self.base_url}/api/embeddings"
            
            payload = {
                "model": self.embedding_model,
                "prompt": text
            }
            
            response = requests.post(url, json=payload, timeout=30)
            response.raise_for_status()
            
            result = response.json()
            if 'embedding' in result:
                return result['embedding']
            else:
                raise ValueError("Invalid embedding response format from Ollama")
                
        except requests.exceptions.ConnectionError:
            logger.error("Cannot connect to Ollama server for embeddings")
            raise Exception("Ollama server is not running. Please start Ollama and ensure the embedding model is available.")
        except Exception as e:
            logger.error(f"Ollama embedding error: {e}")
            raise Exception(f"Embedding request failed: {str(e)}")
    
    async def help_chat(self, query: str, context: Optional[str] = None) -> str:
        """Specialized help chat with fallback"""
        help_context = """You are a helpful AI assistant for the SDLC Dashboard application. 
        You help users with questions about software development lifecycle, project management, 
        UML diagrams, and the application features. Always provide clear, concise, and helpful responses."""
        
        if context:
            help_context += f"\n\nAdditional context: {context}"
        
        messages = [{"role": "user", "content": query}]
        return await self.chat_with_fallback(messages, help_context)
    
    async def research(self, topic: str) -> Dict[str, Any]:
        """Perform research on a topic with fallback"""
        research_prompt = f"""Research the topic: {topic}
        
        Provide a comprehensive summary with the following structure:
        1. Overview
        2. Key points (3-5 main points)
        3. Recent developments
        4. References or sources to explore further
        
        Format your response as JSON with keys: summary, key_points, references"""
        
        messages = [{"role": "user", "content": research_prompt}]
        response = await self.chat_with_fallback(messages)
        
        try:
            # Try to parse as JSON
            result = json.loads(response)
            return result
        except json.JSONDecodeError:
            # If not JSON, create structured response
            return {
                "summary": response,
                "key_points": [],
                "references": []
            }
    
    async def search(self, query: str, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Search functionality with dataset integration"""
        try:
            # Search in multiple collections
            db = get_db()
            if not db:
                return []
                
            results = []
            
            collections_to_search = ["chat_responses", "projects", "research_papers"]
            
            for collection_name in collections_to_search:
                try:
                    if collection_name in db.list_collection_names():
                        collection = db[collection_name]
                        
                        # Simple text search
                        search_results = collection.find(
                            {"$or": [
                                {"query": {"$regex": query, "$options": "i"}},
                                {"name": {"$regex": query, "$options": "i"}},
                                {"title": {"$regex": query, "$options": "i"}},
                                {"description": {"$regex": query, "$options": "i"}}
                            ]}
                        ).limit(5)
                        
                        for result in search_results:
                            results.append({
                                "collection": collection_name,
                                "data": result,
                                "score": 1.0  # Default score
                            })
                except Exception as e:
                    logger.error(f"Error searching collection {collection_name}: {e}")
            
            return results[:10]  # Return top 10 results
            
        except Exception as e:
            logger.error(f"Search error: {e}")
            return []
    
    def generate_project_prompt(self, query: str, category: str) -> str:
        """Generate prompt for project creation"""
        return f"""Generate a detailed project for {category} domain on "{query}". 

Please provide a JSON response with the following structure:
{{
    "name": "Project name (max 100 characters)",
    "category": "{category}",
    "description": "Detailed description (100-200 words explaining what the project does, its purpose, and key features)",
    "idea": "Core idea summary (50-100 words explaining the main concept)",
    "sdlc": {{
        "requirements": "Requirements analysis phase description (2-3 sentences)",
        "design": "Design phase description (2-3 sentences)",
        "implementation": "Implementation phase description (2-3 sentences)",
        "testing": "Testing phase description (2-3 sentences)",
        "deployment": "Deployment phase description (2-3 sentences)",
        "maintenance": "Maintenance phase description (2-3 sentences)"
    }},
    "diagrams": {{
        "class": "Description of class diagram components and relationships",
        "sequence": "Description of sequence diagram flow and interactions",
        "flowchart": "Description of process flowchart and decision points",
        "use_case": "Description of use case diagram actors and scenarios",
        "erd": "Description of entity relationship diagram and data model"
    }}
}}

Make sure the response is valid JSON and relevant to {category} domain."""
    
    def check_health(self) -> bool:
        """Check if Ollama server is running"""
        try:
            response = requests.get(f"{self.base_url}/api/tags", timeout=5)
            return response.status_code == 200
        except:
            return False

# Global Ollama service instance
ollama_service = OllamaService()