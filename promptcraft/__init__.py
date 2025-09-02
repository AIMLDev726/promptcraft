"""
PromptCraft: Advanced prompt enhancement and comparison library.

This library provides tools for enhancing prompts using the 5 principles of 
prompt engineering and comparing prompt performance across different LLMs.

All operations are async and configuration-driven.
"""

from .enhancer import PromptEnhancer
from .comparer import PromptComparer
from .ui import simple_ui
from .models import EnhancementResult, ComparisonResult, LLMConfig
from .config import config_manager
from .llm_factory import LLMFactory

__version__ = "0.1.0"
__all__ = [
    "PromptEnhancer",
    "PromptComparer", 
    "simple_ui",
    "EnhancementResult",
    "ComparisonResult",
    "LLMConfig",
    "config_manager",
    "LLMFactory"
]
