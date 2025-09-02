"""
Custom exceptions for PromptCraft library.
"""


class PromptCraftError(Exception):
    """Base exception class for PromptCraft library."""
    pass


class LLMConfigurationError(PromptCraftError):
    """Raised when LLM configuration is invalid."""
    pass


class PromptEnhancementError(PromptCraftError):
    """Raised when prompt enhancement fails."""
    pass


class PromptComparisonError(PromptCraftError):
    """Raised when prompt comparison fails."""
    pass


class UnsupportedProviderError(PromptCraftError):
    """Raised when an unsupported LLM provider is specified."""
    pass
