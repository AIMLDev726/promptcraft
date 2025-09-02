# API Reference

Complete technical documentation for PromptCraft's classes, methods, and functions.

## Core Classes

### PromptEnhancer

The main class for improving your prompts using the 5 principles of prompt engineering.

```python
class PromptEnhancer:
    """
    Enhances prompts using proven prompt engineering principles.
    
    Args:
        provider (str): AI provider name ('openai', 'anthropic', 'google', etc.)
        model (str, optional): Specific model to use
        config (Config, optional): Configuration object
        **kwargs: Additional provider-specific settings
    """
```

#### Methods

##### `enhance_prompt()`

Improves a single prompt using selected principles.

```python
async def enhance_prompt(
    self,
    prompt: str,
    principles: Optional[List[str]] = None,
    context: Optional[str] = None,
    custom_principles: Optional[List[Dict]] = None
) -> EnhancementResult:
    """
    Enhance a prompt using prompt engineering principles.
    
    Args:
        prompt: The original prompt to enhance
        principles: List of principle names to apply (default: all)
        context: Additional context about your use case
        custom_principles: Custom enhancement rules
        
    Returns:
        EnhancementResult object with enhanced prompt and metadata
        
    Example:
        result = await enhancer.enhance_prompt(
            "Write an email",
            principles=["Give Direction", "Specify Format"]
        )
        print(result.enhanced_prompt)
    """
```

##### `enhance_batch()`

Process multiple prompts efficiently.

```python
async def enhance_batch(
    self,
    prompts: List[str],
    principles: Optional[List[str]] = None,
    context: Optional[str] = None
) -> List[EnhancementResult]:
    """
    Enhance multiple prompts in a single batch.
    
    Args:
        prompts: List of prompts to enhance
        principles: Principles to apply to all prompts
        context: Shared context for all prompts
        
    Returns:
        List of EnhancementResult objects
        
    Example:
        prompts = ["Write an email", "Create a summary"]
        results = await enhancer.enhance_batch(prompts)
    """
```

##### `analyze_quality()`

Get detailed quality metrics for a prompt.

```python
async def analyze_quality(
    self,
    prompt: str
) -> QualityMetrics:
    """
    Analyze the quality of a prompt.
    
    Args:
        prompt: The prompt to analyze
        
    Returns:
        QualityMetrics object with scores and suggestions
        
    Example:
        metrics = await enhancer.analyze_quality("Write a summary")
        print(f"Clarity: {metrics.clarity_score}")
        print(f"Suggestions: {metrics.suggestions}")
    """
```

### PromptComparer

Compare different prompt approaches to find the most effective one.

```python
class PromptComparer:
    """
    Compare different prompts to determine effectiveness.
    
    Args:
        provider (str): AI provider name
        model (str, optional): Specific model to use
        config (Config, optional): Configuration object
    """
```

#### Methods

##### `compare_prompts()`

Compare multiple prompt versions side-by-side.

```python
async def compare_prompts(
    self,
    prompts: List[str],
    evaluation_criteria: Optional[List[str]] = None,
    sample_inputs: Optional[List[str]] = None
) -> List[ComparisonResult]:
    """
    Compare multiple prompts for effectiveness.
    
    Args:
        prompts: List of prompts to compare
        evaluation_criteria: Custom criteria for comparison
        sample_inputs: Test inputs to use for comparison
        
    Returns:
        List of ComparisonResult objects with quality scores
        
    Example:
        results = await comparer.compare_prompts([
            "Write a summary",
            "Write a detailed summary of the key points"
        ])
        
        for result in results:
            print(f"Prompt: {result.prompt}")
            print(f"Score: {result.quality_score}")
    """
```

##### `compare_across_providers()`

Test the same prompt across different AI providers.

```python
async def compare_across_providers(
    self,
    prompt: str,
    providers: List[str],
    evaluation_criteria: Optional[List[str]] = None
) -> List[ProviderComparisonResult]:
    """
    Compare how different AI providers handle the same prompt.
    
    Args:
        prompt: The prompt to test
        providers: List of provider names to test
        evaluation_criteria: Criteria for evaluation
        
    Returns:
        List of ProviderComparisonResult objects
        
    Example:
        results = await comparer.compare_across_providers(
            "Explain quantum computing simply",
            providers=["openai", "anthropic", "google"]
        )
    """
```

### Config

Configuration management for PromptCraft.

```python
class Config:
    """
    Configuration management for PromptCraft.
    
    Attributes:
        providers (Dict): AI provider configurations
        enhancement (Dict): Enhancement settings
        ui (Dict): UI configuration
        performance (Dict): Performance settings
    """
```

#### Class Methods

##### `from_file()`

Load configuration from a YAML file.

```python
@classmethod
def from_file(cls, file_path: str) -> Config:
    """
    Load configuration from a YAML file.
    
    Args:
        file_path: Path to the configuration file
        
    Returns:
        Config object
        
    Example:
        config = Config.from_file("config.yaml")
    """
```

##### `from_dict()`

Create configuration from a dictionary.

```python
@classmethod
def from_dict(cls, config_dict: Dict) -> Config:
    """
    Create configuration from a dictionary.
    
    Args:
        config_dict: Configuration as dictionary
        
    Returns:
        Config object
        
    Example:
        config = Config.from_dict({
            "providers": {
                "openai": {"api_key": "sk-..."}
            }
        })
    """
```

#### Instance Methods

##### `validate()`

Validate the configuration for errors.

```python
def validate(self) -> None:
    """
    Validate the configuration.
    
    Raises:
        ConfigError: If configuration is invalid
        
    Example:
        try:
            config.validate()
            print("Configuration is valid")
        except ConfigError as e:
            print(f"Error: {e}")
    """
```

## Data Models

### EnhancementResult

Result from prompt enhancement operations.

```python
@dataclass
class EnhancementResult:
    """Result from prompt enhancement."""
    
    original_prompt: str
    enhanced_prompt: str
    principles_used: List[str]
    quality_score: float
    reason: str
    suggestions: List[str]
    metadata: Dict[str, Any]
    
    # Properties
    @property
    def improvement_summary(self) -> str:
        """Human-readable summary of improvements made."""
        
    @property
    def word_count_change(self) -> int:
        """Change in word count from original to enhanced."""
```

### ComparisonResult

Result from prompt comparison operations.

```python
@dataclass
class ComparisonResult:
    """Result from prompt comparison."""
    
    prompt: str
    quality_score: float
    response_sample: str
    strengths: List[str]
    weaknesses: List[str]
    estimated_performance: Dict[str, float]
    metadata: Dict[str, Any]
```

### QualityMetrics

Detailed quality analysis of a prompt.

```python
@dataclass
class QualityMetrics:
    """Quality metrics for a prompt."""
    
    overall_score: float
    clarity_score: float
    specificity_score: float
    actionability_score: float
    completeness_score: float
    
    suggestions: List[str]
    strengths: List[str]
    areas_for_improvement: List[str]
    
    @property
    def grade(self) -> str:
        """Letter grade (A-F) based on overall score."""
```

## Utility Functions

### `get_available_providers()`

Get list of available AI providers.

```python
def get_available_providers() -> List[str]:
    """
    Get list of available AI providers.
    
    Returns:
        List of provider names
        
    Example:
        providers = get_available_providers()
        print(providers)  # ['openai', 'anthropic', 'google', ...]
    """
```

### `get_provider_models()`

Get available models for a provider.

```python
def get_provider_models(provider: str) -> List[str]:
    """
    Get available models for a specific provider.
    
    Args:
        provider: Provider name
        
    Returns:
        List of model names
        
    Example:
        models = get_provider_models("openai")
        print(models)  # ['gpt-3.5-turbo', 'gpt-4', ...]
    """
```

### `validate_api_key()`

Test if an API key is valid.

```python
async def validate_api_key(provider: str, api_key: str) -> bool:
    """
    Validate an API key for a provider.
    
    Args:
        provider: Provider name
        api_key: API key to test
        
    Returns:
        True if valid, False otherwise
        
    Example:
        is_valid = await validate_api_key("openai", "sk-...")
        if is_valid:
            print("API key is valid")
    """
```

## Exceptions

### `PromptCraftError`

Base exception for all PromptCraft errors.

```python
class PromptCraftError(Exception):
    """Base exception for PromptCraft."""
    pass
```

### `ConfigError`

Configuration-related errors.

```python
class ConfigError(PromptCraftError):
    """Configuration error."""
    pass
```

### `ProviderError`

AI provider-related errors.

```python
class ProviderError(PromptCraftError):
    """AI provider error."""
    
    def __init__(self, provider: str, message: str, original_error: Exception = None):
        self.provider = provider
        self.original_error = original_error
        super().__init__(f"{provider}: {message}")
```

### `EnhancementError`

Prompt enhancement errors.

```python
class EnhancementError(PromptCraftError):
    """Prompt enhancement error."""
    pass
```

### `RateLimitError`

Rate limiting errors.

```python
class RateLimitError(ProviderError):
    """Rate limit exceeded."""
    
    def __init__(self, provider: str, retry_after: int = None):
        self.retry_after = retry_after
        message = f"Rate limit exceeded"
        if retry_after:
            message += f". Retry after {retry_after} seconds"
        super().__init__(provider, message)
```

## Constants

### Principles

Available enhancement principles.

```python
PRINCIPLES = {
    "Give Direction": {
        "name": "Give Direction",
        "description": "Provide clear, specific instructions",
        "category": "clarity"
    },
    "Specify Format": {
        "name": "Specify Format", 
        "description": "Define output structure and format",
        "category": "structure"
    },
    "Provide Examples": {
        "name": "Provide Examples",
        "description": "Include examples of desired output",
        "category": "guidance"
    },
    "Evaluate Quality": {
        "name": "Evaluate Quality",
        "description": "Set criteria for quality assessment",
        "category": "quality"
    },
    "Divide and Conquer": {
        "name": "Divide and Conquer",
        "description": "Break complex tasks into steps",
        "category": "complexity"
    }
}
```

### Providers

Supported AI providers.

```python
SUPPORTED_PROVIDERS = {
    "openai": {
        "name": "OpenAI",
        "models": ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo"],
        "supports_streaming": True,
        "max_tokens": 4096
    },
    "anthropic": {
        "name": "Anthropic",
        "models": ["claude-3-haiku-20240307", "claude-3-sonnet-20240229", "claude-3-opus-20240229"],
        "supports_streaming": True,
        "max_tokens": 100000
    },
    "google": {
        "name": "Google",
        "models": ["gemini-pro", "gemini-pro-vision"],
        "supports_streaming": False,
        "max_tokens": 2048
    }
}
```

## Type Hints

Common type definitions used throughout PromptCraft.

```python
from typing import Dict, List, Optional, Union, Any, Callable, Awaitable

# Configuration types
ConfigDict = Dict[str, Any]
ProviderConfig = Dict[str, Union[str, int, float, bool]]

# Prompt types
PromptText = str
PrincipleList = List[str]
ContextText = Optional[str]

# Result types
QualityScore = float  # 0.0 to 10.0
EnhancementCallback = Callable[[str], Awaitable[str]]

# Provider types
ProviderName = str
ModelName = str
APIKey = str
```

## Usage Examples

### Basic Usage

```python
import asyncio
from promptcraft import PromptEnhancer, Config

async def main():
    # Initialize with default config
    enhancer = PromptEnhancer(provider="openai", model="gpt-3.5-turbo")
    
    # Enhance a prompt
    result = await enhancer.enhance_prompt(
        "Write a summary",
        principles=["Give Direction", "Specify Format"]
    )
    
    print(f"Original: {result.original_prompt}")
    print(f"Enhanced: {result.enhanced_prompt}")
    print(f"Quality Score: {result.quality_score}")

asyncio.run(main())
```

### Advanced Usage

```python
import asyncio
from promptcraft import PromptEnhancer, PromptComparer, Config

async def advanced_example():
    # Load custom configuration
    config = Config.from_file("my_config.yaml")
    
    # Initialize tools
    enhancer = PromptEnhancer(config=config)
    comparer = PromptComparer(config=config)
    
    # Enhance multiple prompts
    prompts = [
        "Write an email to customers",
        "Create a product description",
        "Draft a social media post"
    ]
    
    enhanced_results = await enhancer.enhance_batch(prompts)
    
    # Compare original vs enhanced
    for original, enhanced in zip(prompts, enhanced_results):
        comparison = await comparer.compare_prompts([
            original,
            enhanced.enhanced_prompt
        ])
        
        print(f"Original score: {comparison[0].quality_score}")
        print(f"Enhanced score: {comparison[1].quality_score}")
        print(f"Improvement: {comparison[1].quality_score - comparison[0].quality_score}")

asyncio.run(advanced_example())
```

### Error Handling

```python
import asyncio
from promptcraft import PromptEnhancer, ProviderError, RateLimitError

async def with_error_handling():
    enhancer = PromptEnhancer(provider="openai")
    
    try:
        result = await enhancer.enhance_prompt("Write a summary")
        print(result.enhanced_prompt)
        
    except RateLimitError as e:
        print(f"Rate limited. Retry after {e.retry_after} seconds")
        await asyncio.sleep(e.retry_after)
        # Retry the request
        
    except ProviderError as e:
        print(f"Provider error: {e}")
        # Handle provider-specific errors
        
    except Exception as e:
        print(f"Unexpected error: {e}")

asyncio.run(with_error_handling())
```

---

*This API reference covers all public classes and methods. For implementation details and private methods, see the source code.*
