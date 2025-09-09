import os
import google.generativeai as genai
from typing import Dict, Any
import logging
import json
import asyncio
import time
from backend.config import settings
from concurrent.futures import ThreadPoolExecutor
from fastapi import HTTPException

logger = logging.getLogger(__name__)

class GeminiService:
    def __init__(self):
        try:
            if not settings.GEMINI_API_KEY:
                raise ValueError("GEMINI_API_KEY not configured")

            genai.configure(api_key=settings.GEMINI_API_KEY)
            self.model = genai.GenerativeModel("gemini-1.5-flash")
            self.executor = ThreadPoolExecutor(max_workers=2)

            # Rate limiting
            self.requests_per_minute = settings.GEMINI_REQUESTS_PER_MINUTE
            self.requests_per_day = settings.GEMINI_REQUESTS_PER_DAY

            # Tracking
            self.minute_requests = []
            self.daily_requests = 0
            self.day_start = time.time()

            logger.info("Gemini service initialized successfully")
        except Exception as e:
            logger.error(f"Failed to initialize Gemini service: {str(e)}")
            raise

    def _clean_old_requests(self):
        """Remove requests older than 1 minute."""
        current_time = time.time()
        self.minute_requests = [req_time for req_time in self.minute_requests
                               if current_time - req_time < 60]

    def _check_daily_limit(self):
        """Reset daily counter if new day."""
        current_time = time.time()
        if current_time - self.day_start > 86400:  # 24 hours
            self.daily_requests = 0
            self.day_start = current_time

    async def _check_rate_limits(self):
        """Check if we can make a request without hitting rate limits."""
        self._clean_old_requests()
        self._check_daily_limit()

        # Check per-minute limit
        if len(self.minute_requests) >= self.requests_per_minute:
            wait_time = 60 - (time.time() - self.minute_requests[0])
            if wait_time > 0:
                logger.warning(f"Rate limit reached. Waiting {wait_time:.1f} seconds")
                raise HTTPException(
                    status_code=429,
                    detail=f"Rate limit exceeded. Please wait {int(wait_time)} seconds."
                )

        # Check daily limit
        if self.daily_requests >= self.requests_per_day:
            raise HTTPException(
                status_code=429,
                detail="Daily request limit exceeded. Please try again tomorrow."
            )

    async def generate_completion(
        self,
        prompt: str,
        temperature: float = 0.7,
        max_tokens: int = 1024,
        retry_count: int = 0
    ) -> Dict[str, Any]:
        try:
            # Check rate limits before making request
            await self._check_rate_limits()

            # Record request time
            current_time = time.time()
            self.minute_requests.append(current_time)
            self.daily_requests += 1

            # Generate response
            response = await self._run_in_threadpool(
                self.model.generate_content,
                prompt,
                generation_config=genai.types.GenerationConfig(
                    temperature=temperature,
                    max_output_tokens=max_tokens
                )
            )

            return {
                "text": response.text,
                "model": "gemini-1.5-flash",
                "source": "gemini",
                "usage": {
                    "requests_remaining_today": self.requests_per_day - self.daily_requests,
                    "requests_remaining_minute": self.requests_per_minute - len(self.minute_requests)
                }
            }

        except HTTPException:
            # Re-raise HTTP exceptions (rate limits, etc.)
            raise
        except Exception as e:
            error_msg = str(e)
            logger.error(f"Gemini completion error: {error_msg}")

            # Handle specific Gemini errors
            if "quota" in error_msg.lower() or "limit" in error_msg.lower():
                if retry_count < 1:  # Reduced max retries
                    retry_delay = 60  # Wait 1 minute for quota issues
                    logger.info(f"Quota exceeded. Waiting {retry_delay} seconds before retry")
                    await asyncio.sleep(retry_delay)
                    return await self.generate_completion(prompt, temperature, max_tokens, retry_count + 1)
                else:
                    raise HTTPException(
                        status_code=429,
                        detail="API quota exceeded. Please try again later."
                    )

            # For other errors, return a generic error
            raise HTTPException(
                status_code=500,
                detail=f"Error generating response: {error_msg}"
            )

    async def _run_in_threadpool(self, func, *args, **kwargs):
        """Helper method to run synchronous code in a thread pool."""
        return await asyncio.get_event_loop().run_in_executor(
            self.executor,
            lambda: func(*args, **kwargs)
        )

    def get_usage_info(self):
        """Get current usage information."""
        self._clean_old_requests()
        self._check_daily_limit()

        return {
            "requests_today": self.daily_requests,
            "requests_this_minute": len(self.minute_requests),
            "daily_limit": self.requests_per_day,
            "minute_limit": self.requests_per_minute,
            "requests_remaining_today": self.requests_per_day - self.daily_requests,
            "requests_remaining_minute": self.requests_per_minute - len(self.minute_requests)
        }

    def __del__(self):
        """Cleanup method to shut down the thread pool."""
        if hasattr(self, 'executor'):
            self.executor.shutdown(wait=False)

# Initialize global Gemini service
gemini_service = GeminiService()
