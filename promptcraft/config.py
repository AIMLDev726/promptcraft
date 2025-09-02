"""
Configuration management for PromptCraft library.
"""

import os
import yaml
from pathlib import Path
from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field

from .exceptions import PromptCraftError


class ProviderConfig(BaseModel):
    """Configuration for a specific LLM provider."""
    models: Dict[str, str] = Field(default_factory=dict)
    env_key: Optional[str] = None
    default_temperature: float = Field(default=0.7)
    default_max_tokens: Optional[int] = Field(default=None)
    additional_params: Dict[str, Any] = Field(default_factory=dict)


class EnhancementConfig(BaseModel):
    """Configuration for prompt enhancement."""
    principles: List[Dict[str, str]] = Field(default_factory=list)
    system_prompt_template: str = ""
    human_prompt_template: str = ""
    response_format: Dict[str, str] = Field(default_factory=dict)


class ComparisonConfig(BaseModel):
    """Configuration for prompt comparison."""
    analysis_prompt_template: str = ""
    metrics_to_calculate: List[str] = Field(default_factory=list)
    comparison_format: Dict[str, Any] = Field(default_factory=dict)


class UIConfig(BaseModel):
    """Configuration for Streamlit UI."""
    title: str = "PromptCraft"
    page_icon: str = "🎨"
    layout: str = "wide"
    sidebar_state: str = "expanded"
    default_provider: str = "openai"
    default_model: str = "gpt-4"
    theme: Dict[str, Any] = Field(default_factory=dict)


class PromptCraftConfig(BaseModel):
    """Main configuration for PromptCraft."""
    providers: Dict[str, ProviderConfig] = Field(default_factory=dict)
    enhancement: EnhancementConfig = Field(default_factory=EnhancementConfig)
    comparison: ComparisonConfig = Field(default_factory=ComparisonConfig)
    ui: UIConfig = Field(default_factory=UIConfig)
    version: str = "0.1.0"


class ConfigManager:
    """Manages configuration loading and caching."""
    
    _instance: Optional['ConfigManager'] = None
    _config: Optional[PromptCraftConfig] = None
    
    def __new__(cls) -> 'ConfigManager':
        """Singleton pattern for config manager."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance
    
    async def load_config(self, config_path: Optional[str] = None) -> PromptCraftConfig:
        """
        Load configuration from YAML file.
        
        Args:
            config_path: Path to configuration file. If None, uses default.
            
        Returns:
            PromptCraftConfig: Loaded configuration
        """
        if self._config is not None:
            return self._config
            
        if config_path is None:
            config_path = self._get_default_config_path()
        
        try:
            config_file = Path(config_path)
            if not config_file.exists():
                # Create default config if it doesn't exist
                await self._create_default_config(config_file)
            
            with open(config_file, 'r', encoding='utf-8') as f:
                config_data = yaml.safe_load(f)
            
            self._config = PromptCraftConfig(**config_data)
            return self._config
            
        except Exception as e:
            raise PromptCraftError(f"Failed to load configuration: {e}")
    
    def _get_default_config_path(self) -> str:
        """Get default configuration file path."""
        current_dir = Path(__file__).parent
        return str(current_dir / "config.yaml")
    
    async def _create_default_config(self, config_path: Path) -> None:
        """Create default configuration file."""
        default_config = self._get_default_config_dict()
        
        config_path.parent.mkdir(parents=True, exist_ok=True)
        with open(config_path, 'w', encoding='utf-8') as f:
            yaml.dump(default_config, f, default_flow_style=False, indent=2)
    
    def _get_default_config_dict(self) -> Dict[str, Any]:
        """Get default configuration as dictionary."""
        return {
            "version": "0.1.0",
            "providers": {
                "openai": {
                    "models": {
                        "gpt-4": "gpt-4-turbo-preview",
                        "gpt-4-turbo": "gpt-4-turbo-preview",
                        "gpt-4o": "gpt-4o",
                        "gpt-4o-mini": "gpt-4o-mini",
                        "gpt-3.5": "gpt-3.5-turbo"
                    },
                    "env_key": "OPENAI_API_KEY",
                    "default_temperature": 0.7,
                    "default_max_tokens": 1000
                },
                "anthropic": {
                    "models": {
                        "claude-3.5-sonnet": "claude-3-5-sonnet-20241022",
                        "claude-3-opus": "claude-3-opus-20240229",
                        "claude-3-sonnet": "claude-3-sonnet-20240229",
                        "claude-3-haiku": "claude-3-haiku-20240307"
                    },
                    "env_key": "ANTHROPIC_API_KEY",
                    "default_temperature": 0.7,
                    "default_max_tokens": 1000
                },
                "google": {
                    "models": {
                        "gemini-2.0-flash": "gemini-2.0-flash-exp",
                        "gemini-1.5-pro": "gemini-1.5-pro",
                        "gemini-1.5-flash": "gemini-1.5-flash"
                    },
                    "env_key": "GOOGLE_API_KEY",
                    "default_temperature": 0.7,
                    "default_max_tokens": 1000
                },
                "bedrock": {
                    "models": {
                        "claude-3.5-sonnet": "anthropic.claude-3-5-sonnet-20241022-v2:0",
                        "claude-3-opus": "anthropic.claude-3-opus-20240229:0",
                        "titan-text": "amazon.titan-text-express-v1"
                    },
                    "env_key": "AWS_ACCESS_KEY_ID",
                    "default_temperature": 0.7,
                    "default_max_tokens": 1000
                },
                "cohere": {
                    "models": {
                        "command-r-plus": "command-r-plus",
                        "command-r": "command-r",
                        "command": "command"
                    },
                    "env_key": "COHERE_API_KEY",
                    "default_temperature": 0.7,
                    "default_max_tokens": 1000
                },
                "ollama": {
                    "models": {
                        "llama3.1": "llama3.1:latest",
                        "llama3.1-70b": "llama3.1:70b",
                        "mistral": "mistral:latest",
                        "codellama": "codellama:latest"
                    },
                    "env_key": None,
                    "default_temperature": 0.7,
                    "default_max_tokens": 1000
                },
                "together": {
                    "models": {
                        "llama-3.1-70b": "meta-llama/Meta-Llama-3.1-70B-Instruct-Turbo",
                        "llama-3.1-8b": "meta-llama/Meta-Llama-3.1-8B-Instruct-Turbo",
                        "mixtral-8x7b": "mistralai/Mixtral-8x7B-Instruct-v0.1"
                    },
                    "env_key": "TOGETHER_API_KEY",
                    "default_temperature": 0.7,
                    "default_max_tokens": 1000
                },
                "nvidia": {
                    "models": {
                        "llama-3.1-nemotron-70b": "nvidia/llama-3.1-nemotron-70b-instruct",
                        "nemotron-4-340b": "nvidia/nemotron-4-340b-instruct"
                    },
                    "env_key": "NVIDIA_API_KEY",
                    "default_temperature": 0.7,
                    "default_max_tokens": 1000
                },
                "ai21": {
                    "models": {
                        "jamba-1.5-large": "jamba-1.5-large",
                        "jamba-1.5-mini": "jamba-1.5-mini"
                    },
                    "env_key": "AI21_API_KEY",
                    "default_temperature": 0.7,
                    "default_max_tokens": 1000
                },
                "fireworks": {
                    "models": {
                        "llama-3.1-70b": "accounts/fireworks/models/llama-v3p1-70b-instruct",
                        "llama-3.1-8b": "accounts/fireworks/models/llama-v3p1-8b-instruct",
                        "mixtral-8x22b": "accounts/fireworks/models/mixtral-8x22b-instruct"
                    },
                    "env_key": "FIREWORKS_API_KEY",
                    "default_temperature": 0.7,
                    "default_max_tokens": 1000
                }
            },
            "enhancement": {
                "principles": [
                    {
                        "name": "Give Direction",
                        "description": "Clearly describe the desired outcome or style in detail or reference a relevant persona to guide the model's output.",
                        "example": "Write an outline of recent advancements in nanotechnology for drug delivery systems in the style of a review article for 'Nature Nanotechnology'."
                    },
                    {
                        "name": "Specify Format",
                        "description": "Define/detail what rules to follow, and the required structure/format the response should take (e.g. numbered list, yaml, json, APA, structured abstract)",
                        "example": "Create a structured abstract for a research paper on machine learning in genetic sequencing, including sections for Objective, Methods, Results, and Conclusion, following APA guidelines."
                    },
                    {
                        "name": "Provide Examples",
                        "description": "Insert a diverse set of examples or test cases where the task was done correctly to illustrate how the task should be correctly executed, enhancing the model's understanding.",
                        "example": "Given examples of successful AI applications in sustainable agriculture, summarize how each application impacts resource efficiency and crop yield."
                    },
                    {
                        "name": "Evaluate Quality",
                        "description": "Identify errors and rate responses, conducting tests to understand what factors contribute to the model's performance and accuracy. Evaluate the quality by executing and re-tuning the prompt several times.",
                        "example": "After generating a literature review on the use of AI in diagnosing rare diseases, evaluate the completeness, relevance, and accuracy of cited studies."
                    },
                    {
                        "name": "Divide Labor",
                        "description": "Break down and split tasks into multiple, smaller steps, chaining them together to achieve comprehensive and nuanced goals.",
                        "example": "First, identify key areas of interest in renewable energy research. Next, generate a series of questions that explore these areas. Finally, compile a list of potential methodologies to investigate these questions."
                    }
                ],
                "system_prompt_template": """You are an expert prompt engineer specializing in research and academic applications. Your task is to enhance prompts using the 5 principles of prompt engineering for research.

THE 5 PRINCIPLES OF PROMPT ENGINEERING FOR RESEARCH:

{principles_text}

Your task is to analyze the given prompt and enhance it by applying these principles. Focus on:
1. Making the direction clearer and more specific
2. Adding proper formatting requirements
3. Including relevant examples when beneficial
4. Adding quality evaluation criteria
5. Breaking down complex tasks into steps

IMPORTANT GUIDELINES:
- Maintain the original intent and core request
- Make the prompt more specific, actionable, and likely to produce high-quality results
- Add structure and clarity without making it overly complex
- Consider the research/academic context
- Ensure the enhanced prompt is significantly better than the original

RESPONSE FORMAT:
Provide your response in the following format:

ENHANCED_PROMPT:
[Your enhanced version of the prompt]

REASONING:
[Detailed explanation of what changes you made and why, referencing which principles you applied]

PRINCIPLES_APPLIED:
[Comma-separated list of principle names you applied]""",
                "human_prompt_template": """Please enhance the following prompt using the 5 principles of prompt engineering for research:

ORIGINAL PROMPT:
{raw_prompt}

Please analyze this prompt and enhance it to make it more effective, clear, and likely to produce high-quality results. Apply the relevant principles from the 5 principles of prompt engineering.""",
                "response_format": {
                    "enhanced_prompt_marker": "ENHANCED_PROMPT:",
                    "reasoning_marker": "REASONING:",
                    "principles_marker": "PRINCIPLES_APPLIED:"
                }
            },
            "comparison": {
                "analysis_prompt_template": """You are an expert prompt engineer. Please analyze and compare the performance of two prompts on the same task.

TASK: {task}

OLD PROMPT:
{old_prompt}

NEW PROMPT: 
{new_prompt}

OLD PROMPT RESPONSE:
{old_response}

NEW PROMPT RESPONSE:
{new_response}

Please provide a detailed comparison in markdown table format that includes:

1. **Quality Assessment** - Rate the overall quality of each response (1-10)
2. **Clarity** - How clear and understandable each response is
3. **Completeness** - How well each response addresses the task
4. **Structure** - Organization and formatting of the response
5. **Specificity** - Level of detail and specificity provided
6. **Actionability** - How actionable/useful the response is
7. **Overall Winner** - Which prompt performed better and why

Format your response as a clean markdown table with proper headers and clear, concise evaluations.""",
                "metrics_to_calculate": [
                    "response_length",
                    "word_count",
                    "sentence_count",
                    "paragraph_count"
                ],
                "comparison_format": {
                    "table_headers": ["Criteria", "Old Prompt", "New Prompt", "Winner"],
                    "rating_scale": "1-10"
                }
            },
            "ui": {
                "title": "PromptCraft",
                "page_icon": "🎨",
                "layout": "wide",
                "sidebar_state": "expanded",
                "default_provider": "openai",
                "default_model": "gpt-4",
                "theme": {
                    "primaryColor": "#FF6B6B",
                    "backgroundColor": "#FFFFFF",
                    "secondaryBackgroundColor": "#F0F2F6",
                    "textColor": "#262730"
                }
            }
        }
    
    async def get_provider_config(self, provider: str) -> ProviderConfig:
        """Get configuration for a specific provider."""
        config = await self.load_config()
        if provider not in config.providers:
            raise PromptCraftError(f"Provider {provider} not found in configuration")
        return config.providers[provider]
    
    async def get_enhancement_config(self) -> EnhancementConfig:
        """Get enhancement configuration."""
        config = await self.load_config()
        return config.enhancement
    
    async def get_comparison_config(self) -> ComparisonConfig:
        """Get comparison configuration."""
        config = await self.load_config()
        return config.comparison
    
    async def get_ui_config(self) -> UIConfig:
        """Get UI configuration."""
        config = await self.load_config()
        return config.ui
    
    def clear_cache(self) -> None:
        """Clear cached configuration."""
        self._config = None


# Global config manager instance
config_manager = ConfigManager()
