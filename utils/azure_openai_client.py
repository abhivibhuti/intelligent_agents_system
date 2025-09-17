"""Azure OpenAI Client for the Intelligent Agents System"""

import asyncio
import logging
from typing import Dict, List, Optional, Any, Union
import openai
from openai import AzureOpenAI
from pydantic import BaseModel, Field
from ..config import settings, AGENT_CONFIGS

logger = logging.getLogger(__name__)

class ChatMessage(BaseModel):
    """Chat message model"""
    role: str = Field(description="Role of the message sender")
    content: str = Field(description="Content of the message")

class ChatResponse(BaseModel):
    """Chat response model"""
    content: str = Field(description="Response content")
    tokens_used: int = Field(description="Number of tokens used")
    model: str = Field(description="Model used for the response")
    finish_reason: str = Field(description="Reason for completion")

class AzureOpenAIClient:
    """Azure OpenAI Client for handling AI interactions"""
    
    def __init__(self, api_key: Optional[str] = None, endpoint: Optional[str] = None):
        """Initialize Azure OpenAI client
        
        Args:
            api_key: Azure OpenAI API key (optional, uses config if not provided)
            endpoint: Azure OpenAI endpoint (optional, uses config if not provided)
        """
        self.api_key = api_key or settings.azure_openai_api_key
        self.endpoint = endpoint or settings.azure_openai_endpoint
        self.api_version = settings.azure_openai_api_version
        self.deployment_name = settings.azure_openai_deployment_name
        
        if not self.api_key or not self.endpoint:
            logger.warning("Azure OpenAI credentials not configured")
            self.client = None
        else:
            self.client = AzureOpenAI(
                api_key=self.api_key,
                api_version=self.api_version,
                azure_endpoint=self.endpoint
            )
    
    def is_configured(self) -> bool:
        """Check if client is properly configured"""
        return self.client is not None
    
    def get_agent_config(self, agent_type: str) -> Dict[str, Any]:
        """Get configuration for specific agent type
        
        Args:
            agent_type: Type of agent (data_analysis, data_storytelling, etc.)
            
        Returns:
            Agent configuration dictionary
        """
        return AGENT_CONFIGS.get(agent_type, AGENT_CONFIGS["data_analysis"])
    
    def create_chat_completion(
        self,
        messages: List[ChatMessage],
        agent_type: str = "data_analysis",
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> ChatResponse:
        """Create a chat completion using Azure OpenAI
        
        Args:
            messages: List of chat messages
            agent_type: Type of agent for configuration
            temperature: Model temperature (optional)
            max_tokens: Maximum tokens (optional)
            **kwargs: Additional parameters
            
        Returns:
            ChatResponse object
            
        Raises:
            Exception: If client is not configured or API call fails
        """
        if not self.is_configured():
            raise Exception("Azure OpenAI client is not configured. Please provide API key and endpoint.")
        
        # Get agent configuration
        config = self.get_agent_config(agent_type)
        
        # Prepare parameters
        params = {
            "model": self.deployment_name,
            "messages": [msg.model_dump() for msg in messages],
            "temperature": temperature or config.get("temperature", settings.temperature),
            "max_tokens": max_tokens or config.get("max_tokens", settings.max_tokens),
            **kwargs
        }
        
        try:
            logger.info(f"Creating chat completion for agent type: {agent_type}")
            response = self.client.chat.completions.create(**params)
            
            return ChatResponse(
                content=response.choices[0].message.content,
                tokens_used=response.usage.total_tokens,
                model=response.model,
                finish_reason=response.choices[0].finish_reason
            )
            
        except Exception as e:
            logger.error(f"Error creating chat completion: {str(e)}")
            raise
    
    async def create_chat_completion_async(
        self,
        messages: List[ChatMessage],
        agent_type: str = "data_analysis",
        temperature: Optional[float] = None,
        max_tokens: Optional[int] = None,
        **kwargs
    ) -> ChatResponse:
        """Create a chat completion asynchronously
        
        Args:
            messages: List of chat messages
            agent_type: Type of agent for configuration
            temperature: Model temperature (optional)
            max_tokens: Maximum tokens (optional)
            **kwargs: Additional parameters
            
        Returns:
            ChatResponse object
        """
        loop = asyncio.get_event_loop()
        return await loop.run_in_executor(
            None,
            self.create_chat_completion,
            messages,
            agent_type,
            temperature,
            max_tokens,
            **kwargs
        )
    
    def create_system_message(self, system_prompt: str) -> ChatMessage:
        """Create a system message
        
        Args:
            system_prompt: System prompt content
            
        Returns:
            ChatMessage object
        """
        return ChatMessage(role="system", content=system_prompt)
    
    def create_user_message(self, user_content: str) -> ChatMessage:
        """Create a user message
        
        Args:
            user_content: User message content
            
        Returns:
            ChatMessage object
        """
        return ChatMessage(role="user", content=user_content)
    
    def create_assistant_message(self, assistant_content: str) -> ChatMessage:
        """Create an assistant message
        
        Args:
            assistant_content: Assistant message content
            
        Returns:
            ChatMessage object
        """
        return ChatMessage(role="assistant", content=assistant_content)
    
    def estimate_tokens(self, text: str) -> int:
        """Estimate token count for text (rough approximation)
        
        Args:
            text: Text to estimate tokens for
            
        Returns:
            Estimated token count
        """
        # Rough estimation: ~4 characters per token for English text
        return len(text) // 4
    
    def truncate_to_token_limit(self, text: str, max_tokens: int) -> str:
        """Truncate text to fit within token limit
        
        Args:
            text: Text to truncate
            max_tokens: Maximum tokens allowed
            
        Returns:
            Truncated text
        """
        estimated_tokens = self.estimate_tokens(text)
        if estimated_tokens <= max_tokens:
            return text
        
        # Truncate to approximately the right length
        chars_per_token = 4
        max_chars = max_tokens * chars_per_token
        
        if len(text) <= max_chars:
            return text
        
        # Truncate and add indicator
        truncated = text[:max_chars - 100]  # Leave room for truncation message
        truncated += "\n\n[Text truncated due to length limitations...]"
        
        return truncated
    
    def create_conversation(
        self,
        system_prompt: str,
        user_message: str,
        context: Optional[str] = None
    ) -> List[ChatMessage]:
        """Create a conversation with system prompt and user message
        
        Args:
            system_prompt: System prompt
            user_message: User message
            context: Optional context to include
            
        Returns:
            List of ChatMessage objects
        """
        messages = [self.create_system_message(system_prompt)]
        
        if context:
            # Add context as part of user message
            full_user_message = f"Context:\n{context}\n\nRequest:\n{user_message}"
        else:
            full_user_message = user_message
        
        messages.append(self.create_user_message(full_user_message))
        
        return messages
    
    def validate_configuration(self) -> Dict[str, Any]:
        """Validate client configuration
        
        Returns:
            Dictionary with validation results
        """
        validation_result = {
            "is_configured": self.is_configured(),
            "has_api_key": bool(self.api_key),
            "has_endpoint": bool(self.endpoint),
            "api_version": self.api_version,
            "deployment_name": self.deployment_name,
            "agent_configs": AGENT_CONFIGS
        }
        
        if self.is_configured():
            try:
                # Test a simple completion to validate credentials
                test_messages = [
                    self.create_system_message("You are a helpful assistant."),
                    self.create_user_message("Hello")
                ]
                response = self.create_chat_completion(
                    test_messages, 
                    max_tokens=10
                )
                validation_result["connection_test"] = "Success"
                validation_result["test_response"] = response.content[:50]
            except Exception as e:
                validation_result["connection_test"] = f"Failed: {str(e)}"
        
        return validation_result
