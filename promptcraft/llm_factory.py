"""
LLM factory and configuration for multiple providers.
"""

import os
import asyncio
from typing import Dict, Any, Optional, Union
from langchain_core.language_models import BaseLLM
from .models import LLMConfig
from .exceptions import PromptCraftError
from .config import config_manager


class LLMFactory:
    """Factory for creating LLM instances from various providers."""
    
    @staticmethod
    async def create_llm(config: Union[Dict[str, Any], LLMConfig]) -> BaseLLM:
        """
        Create an LLM instance from configuration.
        
        Args:
            config: Dictionary containing provider, model_name, and other parameters
                   or LLMConfig object
            
        Returns:
            BaseLLM: Configured LLM instance
            
        Raises:
            PromptCraftError: If provider is not supported or configuration is invalid
        """
        if isinstance(config, dict):
            llm_config = LLMConfig(**config)
        else:
            llm_config = config
            
        provider = llm_config.provider.lower()
        model_name = llm_config.model_name
        
        # Get provider config from configuration manager
        try:
            provider_config = await config_manager.get_provider_config(provider)
        except Exception:
            # Fallback if provider not in config
            provider_config = None
        
        # Get API key from config or environment
        api_key = llm_config.api_key or await LLMFactory._get_api_key_async(provider, provider_config)
        
        # Use provider defaults if not specified
        temperature = llm_config.temperature
        max_tokens = llm_config.max_tokens
        
        if provider_config:
            if temperature == 0.7:  # Default value
                temperature = provider_config.default_temperature
            if max_tokens is None:
                max_tokens = provider_config.default_max_tokens
        
        try:
            if provider == "openai":
                from langchain_openai import ChatOpenAI
                return ChatOpenAI(
                    model=model_name,
                    api_key=api_key,
                    temperature=llm_config.temperature,
                    max_tokens=llm_config.max_tokens,
                    **llm_config.additional_params
                )
                
            elif provider == "anthropic":
                from langchain_anthropic import ChatAnthropic
                return ChatAnthropic(
                    model=model_name,
                    api_key=api_key,
                    temperature=llm_config.temperature,
                    max_tokens=llm_config.max_tokens,
                    **llm_config.additional_params
                )
                
            elif provider == "google":
                from langchain_google_vertexai import ChatVertexAI
                return ChatVertexAI(
                    model_name=model_name,
                    temperature=llm_config.temperature,
                    max_output_tokens=llm_config.max_tokens,
                    **llm_config.additional_params
                )
                
            elif provider == "bedrock" or provider == "aws":
                from langchain_aws import ChatBedrock
                return ChatBedrock(
                    model_id=model_name,
                    model_kwargs={
                        "temperature": llm_config.temperature,
                        "max_tokens": llm_config.max_tokens,
                        **llm_config.additional_params
                    }
                )
                
            elif provider == "cohere":
                from langchain_cohere import ChatCohere
                return ChatCohere(
                    model=model_name,
                    cohere_api_key=api_key,
                    temperature=llm_config.temperature,
                    max_tokens=llm_config.max_tokens,
                    **llm_config.additional_params
                )
                
            elif provider == "fireworks":
                from langchain_fireworks import ChatFireworks
                return ChatFireworks(
                    model=model_name,
                    fireworks_api_key=api_key,
                    temperature=llm_config.temperature,
                    max_tokens=llm_config.max_tokens,
                    **llm_config.additional_params
                )
                
            elif provider == "ollama":
                from langchain_ollama import ChatOllama
                return ChatOllama(
                    model=model_name,
                    temperature=llm_config.temperature,
                    **llm_config.additional_params
                )
                
            elif provider == "together":
                from langchain_together import ChatTogether
                return ChatTogether(
                    model=model_name,
                    together_api_key=api_key,
                    temperature=llm_config.temperature,
                    max_tokens=llm_config.max_tokens,
                    **llm_config.additional_params
                )
                
            elif provider == "ai21":
                from langchain_ai21 import ChatAI21
                return ChatAI21(
                    model=model_name,
                    api_key=api_key,
                    temperature=llm_config.temperature,
                    max_tokens=llm_config.max_tokens,
                    **llm_config.additional_params
                )
                
            elif provider == "nvidia":
                from langchain_nvidia_ai_endpoints import ChatNVIDIA
                return ChatNVIDIA(
                    model=model_name,
                    api_key=api_key,
                    temperature=llm_config.temperature,
                    max_tokens=llm_config.max_tokens,
                    **llm_config.additional_params
                )
                
            else:
                raise PromptCraftError(
                    f"Unsupported provider: {provider}. "
                    f"Supported providers: openai, anthropic, google, bedrock, cohere, "
                    f"fireworks, ollama, together, ai21, nvidia"
                )
                
        except ImportError as e:
            raise PromptCraftError(
                f"Provider {provider} requires additional dependencies. "
                f"Install with: pip install langchain-{provider}. Error: {e}"
            )
        except Exception as e:
            raise PromptCraftError(
                f"Failed to create LLM for provider {provider}: {e}"
            )
    
    @staticmethod
    async def _get_api_key_async(provider: str, provider_config=None) -> Optional[str]:
        """Get API key from environment variables based on provider."""
        if provider_config and provider_config.env_key:
            return os.getenv(provider_config.env_key)
        
        # Fallback to static mapping
        env_keys = {
            "openai": "OPENAI_API_KEY",
            "anthropic": "ANTHROPIC_API_KEY", 
            "google": "GOOGLE_API_KEY",
            "bedrock": "AWS_ACCESS_KEY_ID",
            "aws": "AWS_ACCESS_KEY_ID",
            "cohere": "COHERE_API_KEY",
            "fireworks": "FIREWORKS_API_KEY",
            "together": "TOGETHER_API_KEY",
            "ai21": "AI21_API_KEY",
            "nvidia": "NVIDIA_API_KEY"
        }
        
        key_name = env_keys.get(provider)
        if key_name:
            return os.getenv(key_name)
        return None
    
    @staticmethod
    async def get_available_models_async(provider: str) -> Dict[str, str]:
        """Get available models for a provider from configuration."""
        try:
            provider_config = await config_manager.get_provider_config(provider)
            return provider_config.models
        except Exception:
            return {}
    
    @staticmethod
    async def validate_provider_async(provider: str) -> bool:
        """Validate if a provider is supported."""
        config = await config_manager.load_config()
        return provider.lower() in config.providers


# Remove the old static methods and DEFAULT_MODELS
# All configuration is now managed through the config system
