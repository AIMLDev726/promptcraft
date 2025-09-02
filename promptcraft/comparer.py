"""
PromptComparer: Compare performance between old and new prompts.
"""

import asyncio
from typing import Dict, Any, Union, List
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseLLM

from .models import LLMConfig, ComparisonResult
from .llm_factory import LLMFactory
from .exceptions import PromptComparisonError
from .config import config_manager


class PromptComparer:
    """
    Compare the performance of old vs enhanced prompts by testing them with the same task.
    
    All operations are async and use configuration-driven templates.
    """
    
    def __init__(self, llm: Union[Dict[str, Any], LLMConfig, BaseLLM, None] = None):
        """
        Initialize PromptComparer.
        
        Args:
            llm: LLM configuration dictionary, LLMConfig object, or BaseLLM instance.
                 If None, will use a default configuration that can be overridden per comparison.
                 Examples:
                 - {"provider": "openai", "model_name": "gpt-4", "api_key": "sk-..."}
                 - {"provider": "anthropic", "model_name": "claude-3-5-sonnet"}
        """
        self.llm_config = llm
        self._llm_instance = None
        self._comparison_config = None
        
    async def _get_llm(self, override_llm: Union[Dict[str, Any], LLMConfig, BaseLLM, None] = None) -> BaseLLM:
        """Get or create LLM instance."""
        if override_llm:
            if isinstance(override_llm, BaseLLM):
                return override_llm
            else:
                return await LLMFactory.create_llm(override_llm)
        
        if self._llm_instance is None:
            if self.llm_config is None:
                # Get default configuration from config manager
                ui_config = await config_manager.get_ui_config()
                default_config = {
                    "provider": ui_config.default_provider,
                    "model_name": ui_config.default_model,
                    "temperature": 0.7
                }
                self._llm_instance = await LLMFactory.create_llm(default_config)
            elif isinstance(self.llm_config, BaseLLM):
                self._llm_instance = self.llm_config
            else:
                self._llm_instance = await LLMFactory.create_llm(self.llm_config)
        return self._llm_instance
    
    async def _get_comparison_config(self):
        """Get comparison configuration."""
        if self._comparison_config is None:
            self._comparison_config = await config_manager.get_comparison_config()
        return self._comparison_config
    
    async def perform_compare(
        self, 
        task: str, 
        old_prompt: str, 
        new_prompt: str,
        llm: Union[Dict[str, Any], LLMConfig, BaseLLM, None] = None
    ) -> ComparisonResult:
        """
        Compare performance between old and new prompts on a given task.
        
        Args:
            task: The task or question to test both prompts against
            old_prompt: The original prompt
            new_prompt: The enhanced prompt
            llm: Optional LLM configuration to override the instance default
            
        Returns:
            ComparisonResult: Contains responses from both prompts and detailed comparison
            
        Raises:
            PromptComparisonError: If comparison fails
        """
        try:
            llm_instance = await self._get_llm(llm)
            
            # Run both prompts with the same task
            old_response, new_response = await asyncio.gather(
                self._run_prompt_with_task(llm_instance, old_prompt, task),
                self._run_prompt_with_task(llm_instance, new_prompt, task),
                return_exceptions=True
            )
            
            # Handle exceptions
            if isinstance(old_response, Exception):
                old_response = f"Error executing old prompt: {str(old_response)}"
            if isinstance(new_response, Exception):
                new_response = f"Error executing new prompt: {str(new_response)}"
            
            # Generate comparison analysis
            comparison_analysis = await self._generate_comparison_analysis_async(
                llm_instance, task, old_prompt, new_prompt, old_response, new_response
            )
            
            # Calculate performance metrics
            performance_metrics = await self._calculate_performance_metrics_async(old_response, new_response)
            
            return ComparisonResult(
                old_prompt_response=old_response,
                new_prompt_response=new_response,
                compare=comparison_analysis,
                performance_metrics=performance_metrics
            )
            
        except Exception as e:
            raise PromptComparisonError(f"Failed to perform prompt comparison: {str(e)}")
    
    async def _run_prompt_with_task(self, llm: BaseLLM, prompt: str, task: str) -> str:
        """Run a prompt with the given task."""
        # Combine the prompt template with the actual task
        full_prompt = f"{prompt}\\n\\nTask: {task}"
        
        message = HumanMessage(content=full_prompt)
        response = await llm.ainvoke([message])
        
        return response.content
    
    async def _generate_comparison_analysis_async(
        self, 
        llm: BaseLLM, 
        task: str, 
        old_prompt: str, 
        new_prompt: str, 
        old_response: str, 
        new_response: str
    ) -> str:
        """Generate detailed comparison analysis in markdown table format using config."""
        
        comparison_config = await self._get_comparison_config()
        
        analysis_prompt = comparison_config.analysis_prompt_template.format(
            task=task,
            old_prompt=old_prompt,
            new_prompt=new_prompt,
            old_response=old_response,
            new_response=new_response
        )

        messages = [HumanMessage(content=analysis_prompt)]
        response = await llm.ainvoke(messages)
        
        return response.content
    
    async def _calculate_performance_metrics_async(self, old_response: str, new_response: str) -> Dict[str, Any]:
        """Calculate performance metrics based on configuration."""
        comparison_config = await self._get_comparison_config()
        
        metrics = {}
        
        for metric in comparison_config.metrics_to_calculate:
            if metric == "response_length":
                metrics["old_response_length"] = len(old_response)
                metrics["new_response_length"] = len(new_response)
                metrics["length_improvement"] = len(new_response) - len(old_response)
            elif metric == "word_count":
                old_words = len(old_response.split())
                new_words = len(new_response.split())
                metrics["old_word_count"] = old_words
                metrics["new_word_count"] = new_words
                metrics["word_count_improvement"] = new_words - old_words
            elif metric == "sentence_count":
                old_sentences = len([s for s in old_response.split('.') if s.strip()])
                new_sentences = len([s for s in new_response.split('.') if s.strip()])
                metrics["old_sentence_count"] = old_sentences
                metrics["new_sentence_count"] = new_sentences
                metrics["sentence_count_improvement"] = new_sentences - old_sentences
            elif metric == "paragraph_count":
                old_paragraphs = len([p for p in old_response.split('\\n\\n') if p.strip()])
                new_paragraphs = len([p for p in new_response.split('\\n\\n') if p.strip()])
                metrics["old_paragraph_count"] = old_paragraphs
                metrics["new_paragraph_count"] = new_paragraphs
                metrics["paragraph_count_improvement"] = new_paragraphs - old_paragraphs
        
        return metrics
