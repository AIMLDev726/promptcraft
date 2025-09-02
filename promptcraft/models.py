"""
Pydantic models for PromptCraft library.
"""

from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field


class LLMConfig(BaseModel):
    """Configuration for LLM providers."""
    
    provider: str = Field(..., description="LLM provider name (e.g., 'openai', 'anthropic')")
    model_name: str = Field(..., description="Model name (e.g., 'gpt-4', 'claude-3-5-sonnet')")
    api_key: Optional[str] = Field(None, description="API key (can be set via environment variables)")
    temperature: float = Field(default=0.7, description="Temperature for generation")
    max_tokens: Optional[int] = Field(default=None, description="Maximum tokens to generate")
    additional_params: Dict[str, Any] = Field(default_factory=dict, description="Additional provider-specific parameters")


class EnhancementResult(BaseModel):
    """Result from prompt enhancement."""
    
    old_prompt: str = Field(..., description="Original prompt")
    enhanced_prompt: str = Field(..., description="Enhanced prompt using 5 principles")
    reason: str = Field(..., description="Detailed explanation of enhancements made")
    principles_applied: List[str] = Field(..., description="List of principles applied")
    

class ComparisonResult(BaseModel):
    """Result from prompt comparison."""
    
    old_prompt_response: str = Field(..., description="Response from old prompt")
    new_prompt_response: str = Field(..., description="Response from enhanced prompt")
    compare: str = Field(..., description="Markdown table comparing the results")
    performance_metrics: Dict[str, Any] = Field(default_factory=dict, description="Performance comparison metrics")


class PromptPrinciple(BaseModel):
    """Individual prompt engineering principle."""
    
    name: str = Field(..., description="Principle name")
    description: str = Field(..., description="Principle description")
    example: str = Field(..., description="Example of principle application")
    

class EnhancementAnalysis(BaseModel):
    """Detailed analysis of prompt enhancement."""
    
    original_issues: List[str] = Field(..., description="Issues identified in original prompt")
    improvements_made: List[str] = Field(..., description="Improvements made to prompt")
    principles_used: List[PromptPrinciple] = Field(..., description="Principles applied")
    confidence_score: float = Field(..., ge=0.0, le=1.0, description="Confidence in enhancement quality")
