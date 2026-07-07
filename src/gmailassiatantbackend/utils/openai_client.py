import openai
from openai import APIError, APIConnectionError, RateLimitError
from tenacity import retry, stop_after_attempt, wait_exponential, retry_if_exception_type
import time
import json
from typing import Optional, Dict, Any, Type, TypeVar
from pydantic import BaseModel
from ..config import get_settings

T = TypeVar('T', bound=BaseModel)


class OpenAIClient:
    _instance: Optional['OpenAIClient'] = None
    
    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance
    
    def __init__(self):
        if self._initialized:
            return
        
        settings = get_settings()
        self.client = openai.AsyncOpenAI(api_key=settings.OPENAI_API_KEY)
        self.model = settings.OPENAI_MODEL
        
        # Cost per 1k tokens (USD) - approximate for GPT-4o
        self.input_cost_per_1k = 0.005
        self.output_cost_per_1k = 0.015
        
        self._initialized = True
    
    def _calculate_cost(self, prompt_tokens: int, completion_tokens: int) -> float:
        input_cost = (prompt_tokens / 1000) * self.input_cost_per_1k
        output_cost = (completion_tokens / 1000) * self.output_cost_per_1k
        return round(input_cost + output_cost, 6)
    
    @retry(
        stop=stop_after_attempt(3),
        wait=wait_exponential(multiplier=1, min=2, max=10),
        retry=retry_if_exception_type((APIConnectionError, RateLimitError))
    )
    async def chat_completion(
        self,
        messages: list,
        temperature: float = 0.7,
        max_tokens: int = 2000,
        response_format: Optional[Dict] = {"type": "json_object"}
    ) -> Dict[str, Any]:
        start_time = time.time()
        
        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                temperature=temperature,
                max_tokens=max_tokens,
                response_format=response_format
            )
            
            execution_time = (time.time() - start_time) * 1000
            
            usage = response.usage
            prompt_tokens = usage.prompt_tokens if usage else 0
            completion_tokens = usage.completion_tokens if usage else 0
            total_tokens = usage.total_tokens if usage else 0
            cost = self._calculate_cost(prompt_tokens, completion_tokens)
            
            content = response.choices[0].message.content
            result = json.loads(content) if content else {}
            
            return {
                "result": result,
                "execution_time_ms": execution_time,
                "prompt_tokens": prompt_tokens,
                "completion_tokens": completion_tokens,
                "total_tokens": total_tokens,
                "cost_estimate_usd": cost,
                "success": True
            }
            
        except APIError as e:
            execution_time = (time.time() - start_time) * 1000
            return {
                "result": None,
                "execution_time_ms": execution_time,
                "prompt_tokens": 0,
                "completion_tokens": 0,
                "total_tokens": 0,
                "cost_estimate_usd": 0.0,
                "success": False,
                "error": str(e)
            }
    
    async def structured_completion(
        self,
        system_prompt: str,
        user_content: str,
        temperature: float = 0.7,
        max_tokens: int = 2000
    ) -> Dict[str, Any]:
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_content}
        ]
        return await self.chat_completion(
            messages=messages,
            temperature=temperature,
            max_tokens=max_tokens
        )


def get_openai_client() -> OpenAIClient:
    return OpenAIClient()
