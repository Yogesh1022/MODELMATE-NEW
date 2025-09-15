import aiohttp
import json
import logging
from typing import List, Dict, Any, Optional

logger = logging.getLogger(__name__)

class OllamaClient:
    def __init__(self, base_url: str = "http://localhost:11434"):
        self.base_url = base_url

    async def chat(self, messages: List[Dict[str, str]], context: Optional[str] = None, model: str = "local-model") -> str:
        """Send a chat request to Ollama"""
        try:
            async with aiohttp.ClientSession() as session:
                data = {
                    "model": model,
                    "messages": messages,
                    "stream": False
                }
                if context:
                    data["context"] = context

                async with session.post(f"{self.base_url}/api/chat", json=data) as response:
                    response.raise_for_status()
                    result = await response.json()
                    return result["message"]["content"]

        except Exception as e:
            logger.error(f"Ollama chat error: {e}")
            raise

    async def search(self, query: str, filters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Search through indexed documents"""
        try:
            async with aiohttp.ClientSession() as session:
                data = {
                    "query": query
                }
                if filters:
                    data["filters"] = filters

                async with session.post(f"{self.base_url}/api/search", json=data) as response:
                    response.raise_for_status()
                    result = await response.json()
                    return result["results"]

        except Exception as e:
            logger.error(f"Ollama search error: {e}")
            raise

    async def research(self, topic: str) -> str:
        """Perform research on a topic"""
        try:
            async with aiohttp.ClientSession() as session:
                data = {
                    "topic": topic,
                    "depth": "detailed"
                }

                async with session.post(f"{self.base_url}/api/research", json=data) as response:
                    response.raise_for_status()
                    result = await response.json()
                    return json.dumps(result)

        except Exception as e:
            logger.error(f"Ollama research error: {e}")
            raise

    async def help_chat(self, query: str, context: Optional[str] = None) -> Dict[str, Any]:
        """Process a help request"""
        try:
            async with aiohttp.ClientSession() as session:
                data = {
                    "query": query,
                    "context": context
                }

                async with session.post(f"{self.base_url}/api/help", json=data) as response:
                    response.raise_for_status()
                    return await response.json()

        except Exception as e:
            logger.error(f"Ollama help chat error: {e}")
            raise

# Create a singleton instance
ollama_client = OllamaClient()
