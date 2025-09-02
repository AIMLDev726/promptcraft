"""
PromptEnhancer: Enhance prompts using the 5 principles of prompt engineering.
"""

import asyncio
from typing import Dict, Any, Union, List
from langchain_core.messages import HumanMessage, SystemMessage
from langchain_core.language_models import BaseLLM

from .models import LLMConfig, EnhancementResult, PromptPrinciple
from .llm_factory import LLMFactory
from .exceptions import PromptEnhancementError
from .config import config_manager


class PromptEnhancer:
    """
    Enhance prompts using the 5 principles of prompt engineering for research.
    
    All operations are async and use configuration-driven templates and principles.
    """
    
    def __init__(self, llm: Union[Dict[str, Any], LLMConfig, BaseLLM]):
        """
        Initialize PromptEnhancer.
        
        Args:
            llm: LLM configuration dictionary, LLMConfig object, or BaseLLM instance
                Examples:
                - {"provider": "openai", "model_name": "gpt-4", "api_key": "sk-..."}
                - {"provider": "anthropic", "model_name": "claude-3-5-sonnet"}
                - {"provider": "google", "model_name": "gemini-2.0-flash"}
        """
        self.llm_config = llm
        self._llm_instance = None
        self._enhancement_config = None
        
    async def _get_llm(self) -> BaseLLM:
        """Get or create LLM instance."""
        if self._llm_instance is None:
            if isinstance(self.llm_config, BaseLLM):
                self._llm_instance = self.llm_config
            else:
                self._llm_instance = await LLMFactory.create_llm(self.llm_config)
        return self._llm_instance
    
    async def _get_enhancement_config(self):
        """Get enhancement configuration."""
        if self._enhancement_config is None:
            self._enhancement_config = await config_manager.get_enhancement_config()
        return self._enhancement_config
    
    async def enhance_prompt(self, raw_prompt: str) -> EnhancementResult:
        """
        Enhance a raw prompt using the 5 principles of prompt engineering.
        
        Args:
            raw_prompt: The original prompt to enhance
            
        Returns:
            EnhancementResult: Contains old_prompt, enhanced_prompt, reason, and principles_applied
            
        Raises:
            PromptEnhancementError: If enhancement fails
        """
        try:
            llm = await self._get_llm()
            enhancement_config = await self._get_enhancement_config()
            
            system_prompt = await self._create_enhancement_system_prompt_async(enhancement_config)
            human_prompt = await self._create_enhancement_human_prompt_async(raw_prompt, enhancement_config)
            
            messages = [
                SystemMessage(content=system_prompt),
                HumanMessage(content=human_prompt)
            ]
            
            response = await llm.ainvoke(messages)
            
            # Parse the response to extract enhanced prompt and reasoning
            result = await self._parse_enhancement_response_async(response.content, raw_prompt, enhancement_config)
            
            return result
            
        except Exception as e:
            raise PromptEnhancementError(f"Failed to enhance prompt: {str(e)}")
    
    async def _create_enhancement_system_prompt_async(self, config) -> str:
        """Create the system prompt for enhancement using config."""
        principles = config.principles
        principles_text = "\\n\\n".join([
            f"**{i+1}. {principle['name']}**\\n"
            f"{principle['description']}\\n"
            f"Example: {principle['example']}"
            for i, principle in enumerate(principles)
        ])
        
        return config.system_prompt_template.format(principles_text=principles_text)

    async def _create_enhancement_human_prompt_async(self, raw_prompt: str, config) -> str:
        """Create the human prompt for enhancement using config."""
        return config.human_prompt_template.format(raw_prompt=raw_prompt)

    async def _parse_enhancement_response_async(self, response: str, original_prompt: str, config) -> EnhancementResult:
        """Parse the LLM response to extract enhancement results using config."""
        try:
            # Get response format markers from config
            format_config = config.response_format
            enhanced_marker = format_config.get("enhanced_prompt_marker", "ENHANCED_PROMPT:")
            reasoning_marker = format_config.get("reasoning_marker", "REASONING:")
            principles_marker = format_config.get("principles_marker", "PRINCIPLES_APPLIED:")
            
            # Split response into sections
            sections = {}
            current_section = None
            current_content = []
            
            for line in response.split('\n'):
                line = line.strip()
                if line.startswith(enhanced_marker):
                    if current_section:
                        sections[current_section] = '\n'.join(current_content).strip()
                    current_section = 'enhanced_prompt'
                    current_content = []
                elif line.startswith(reasoning_marker):
                    if current_section:
                        sections[current_section] = '\n'.join(current_content).strip()
                    current_section = 'reasoning'
                    current_content = []
                elif line.startswith(principles_marker):
                    if current_section:
                        sections[current_section] = '\n'.join(current_content).strip()
                    current_section = 'principles_applied'
                    current_content = []
                else:
                    if current_section:
                        current_content.append(line)
            
            # Add the last section
            if current_section and current_content:
                sections[current_section] = '\n'.join(current_content).strip()
            
            enhanced_prompt = sections.get('enhanced_prompt', '').strip()
            reasoning = sections.get('reasoning', '').strip()
            principles_text = sections.get('principles_applied', '').strip()
            
            # Parse principles applied
            principles_applied = []
            if principles_text:
                principles_applied = [p.strip() for p in principles_text.split(',') if p.strip()]
            
            # Fallback if parsing fails
            if not enhanced_prompt:
                enhanced_prompt = response.strip()
                reasoning = "Enhanced prompt generated but parsing of detailed reasoning failed."
                principles_applied = ["Give Direction", "Specify Format"]
            
            return EnhancementResult(
                old_prompt=original_prompt,
                enhanced_prompt=enhanced_prompt,
                reason=reasoning,
                principles_applied=principles_applied
            )
            
        except Exception as e:
            # Fallback result if parsing completely fails
            return EnhancementResult(
                old_prompt=original_prompt,
                enhanced_prompt=response.strip(),
                reason=f"Enhancement completed but detailed analysis failed: {str(e)}",
                principles_applied=["Give Direction"]
            )
    
    async def get_available_principles_async(self) -> List[PromptPrinciple]:
        """Get available enhancement principles from configuration."""
        config = await self._get_enhancement_config()
        return [
            PromptPrinciple(
                name=principle['name'],
                description=principle['description'], 
                example=principle['example']
            )
            for principle in config.principles
        ]
