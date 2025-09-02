"""
Simple Streamlit UI for PromptCraft library.
"""

import asyncio
import streamlit as st
import os
from typing import Dict, Any, Optional

from promptcraft.enhancer import PromptEnhancer
from promptcraft.comparer import PromptComparer
from promptcraft.models import LLMConfig
from promptcraft.exceptions import PromptCraftError
from promptcraft.llm_factory import LLMFactory
from promptcraft.config import config_manager


def simple_ui():
    """
    Launch the PromptCraft Streamlit interface.
    
    This provides a user-friendly web interface for prompt enhancement and comparison.
    All operations are async and configuration-driven.
    """
    # Initialize async components
    if 'config_loaded' not in st.session_state:
        st.session_state.config_loaded = False
        st.session_state.ui_config = None
        st.session_state.providers = {}
    
    # Load configuration asynchronously
    if not st.session_state.config_loaded:
        try:
            config = asyncio.run(_load_config_async())
            st.session_state.ui_config = config['ui_config']
            st.session_state.providers = config['providers']
            st.session_state.config_loaded = True
        except Exception as e:
            st.error(f"Failed to load configuration: {e}")
            return
    
    ui_config = st.session_state.ui_config
    providers = st.session_state.providers
    
    st.set_page_config(
        page_title=ui_config.title,
        page_icon=ui_config.page_icon,
        layout=ui_config.layout,
        initial_sidebar_state=ui_config.sidebar_state
    )
    
    st.title(f"{ui_config.page_icon} {ui_config.title}")
    st.markdown("*Advanced prompt enhancement using the 5 principles of prompt engineering*")
    
    # Sidebar for LLM configuration
    with st.sidebar:
        st.header("🔧 LLM Configuration")
        
        # Provider selection
        provider_options = list(providers.keys())
        default_provider_index = 0
        if ui_config.default_provider in provider_options:
            default_provider_index = provider_options.index(ui_config.default_provider)
        
        provider = st.selectbox(
            "Select Provider",
            options=provider_options,
            index=default_provider_index,
            help="Choose your preferred LLM provider"
        )
        
        # Model selection with defaults from config
        provider_config = providers.get(provider, {})
        models = provider_config.get('models', {})
        
        if models:
            model_options = list(models.keys()) + ["custom"]
            default_model_index = 0
            if ui_config.default_model in model_options:
                default_model_index = model_options.index(ui_config.default_model)
            
            selected_model = st.selectbox("Select Model", options=model_options, index=default_model_index)
            
            if selected_model == "custom":
                model_name = st.text_input("Custom Model Name", placeholder="Enter model name")
            else:
                model_name = models[selected_model]
                st.info(f"Using: {model_name}")
        else:
            model_name = st.text_input("Model Name", placeholder="Enter model name")
        
        # API Key
        api_key = st.text_input(
            "API Key (optional)", 
            type="password",
            help="Leave empty to use environment variables"
        )
        
        # Advanced settings
        with st.expander("Advanced Settings"):
            default_temp = provider_config.get('default_temperature', 0.7)
            default_tokens = provider_config.get('default_max_tokens', 1000)
            
            temperature = st.slider("Temperature", 0.0, 2.0, default_temp, 0.1)
            max_tokens = st.number_input("Max Tokens", min_value=1, max_value=4096, value=default_tokens)
    
    # Main interface tabs
    tab1, tab2 = st.tabs(["🚀 Enhance Prompt", "⚖️ Compare Prompts"])
    
    with tab1:
        st.header("Enhance Your Prompt")
        st.markdown("Transform your raw prompt using the 5 principles of prompt engineering.")
        
        # Input
        raw_prompt = st.text_area(
            "Enter your raw prompt:",
            height=150,
            placeholder="Write a story about AI...",
            help="Enter the prompt you want to enhance"
        )
        
        col1, col2 = st.columns([1, 4])
        with col1:
            enhance_button = st.button("🎯 Enhance Prompt", type="primary")
        
        if enhance_button and raw_prompt.strip():
            try:
                with st.spinner("Enhancing your prompt..."):
                    # Create LLM config
                    llm_config = _create_llm_config(provider, model_name, api_key, temperature, max_tokens)
                    
                    # Run enhancement
                    result = asyncio.run(_enhance_prompt_async(llm_config, raw_prompt))
                    
                    # Display results
                    st.success("✨ Prompt enhanced successfully!")
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("📝 Original Prompt")
                        st.text_area("", value=result['old_prompt'], height=200, disabled=True)
                    
                    with col2:
                        st.subheader("✨ Enhanced Prompt")
                        st.text_area("", value=result['enhanced_prompt'], height=200, disabled=True)
                    
                    st.subheader("🔍 Enhancement Analysis")
                    st.markdown(result['reason'])
                    
                    st.subheader("📋 Principles Applied")
                    for principle in result['principles_applied']:
                        st.badge(principle, type="secondary")
                        
            except Exception as e:
                st.error(f"❌ Enhancement failed: {str(e)}")
        
        elif enhance_button:
            st.warning("Please enter a prompt to enhance.")
    
    with tab2:
        st.header("Compare Prompt Performance")
        st.markdown("Test and compare the performance of two prompts on the same task.")
        
        # Input task
        task = st.text_area(
            "Test Task/Question:",
            height=100,
            placeholder="Write a compelling product description for a new smartphone...",
            help="The task or question to test both prompts against"
        )
        
        col1, col2 = st.columns(2)
        
        with col1:
            st.subheader("📝 Old Prompt")
            old_prompt = st.text_area(
                "Enter old prompt:",
                height=150,
                key="old_prompt",
                placeholder="Your original prompt..."
            )
        
        with col2:
            st.subheader("✨ New Prompt")
            new_prompt = st.text_area(
                "Enter new prompt:",
                height=150,
                key="new_prompt", 
                placeholder="Your enhanced prompt..."
            )
        
        compare_button = st.button("⚖️ Compare Prompts", type="primary")
        
        if compare_button and task.strip() and old_prompt.strip() and new_prompt.strip():
            try:
                with st.spinner("Comparing prompts..."):
                    # Create LLM config
                    llm_config = _create_llm_config(provider, model_name, api_key, temperature, max_tokens)
                    
                    # Run comparison
                    result = asyncio.run(_compare_prompts_async(llm_config, task, old_prompt, new_prompt))
                    
                    # Display results
                    st.success("✅ Comparison completed!")
                    
                    # Response comparison
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.subheader("📝 Old Prompt Response")
                        st.text_area("", value=result['old_prompt_response'], height=300, disabled=True, key="old_response")
                    
                    with col2:
                        st.subheader("✨ New Prompt Response")
                        st.text_area("", value=result['new_prompt_response'], height=300, disabled=True, key="new_response")
                    
                    # Detailed comparison
                    st.subheader("📊 Detailed Comparison")
                    st.markdown(result['compare'])
                    
                    # Performance metrics
                    if result['performance_metrics']:
                        st.subheader("📈 Performance Metrics")
                        metrics = result['performance_metrics']
                        
                        col1, col2, col3, col4 = st.columns(4)
                        with col1:
                            st.metric("Old Response Length", metrics['old_response_length'])
                        with col2:
                            st.metric("New Response Length", metrics['new_response_length'])
                        with col3:
                            st.metric("Length Change", metrics['length_improvement'])
                        with col4:
                            st.metric("Word Count Change", metrics['word_count_improvement'])
                        
            except Exception as e:
                st.error(f"❌ Comparison failed: {str(e)}")
        
        elif compare_button:
            if not task.strip():
                st.warning("Please enter a task to test the prompts against.")
            elif not old_prompt.strip():
                st.warning("Please enter the old prompt.")
            elif not new_prompt.strip():
                st.warning("Please enter the new prompt.")
    
    # Footer
    st.markdown("---")
    st.markdown(
        "💡 **Tip**: Set your API keys as environment variables for better security. "
        "Example: `export OPENAI_API_KEY=your-key-here`"
    )


def _create_llm_config(provider: str, model_name: str, api_key: str, temperature: float, max_tokens: int) -> Dict[str, Any]:
    """Create LLM configuration dictionary."""
    config = {
        "provider": provider,
        "model_name": model_name,
        "temperature": temperature,
        "max_tokens": max_tokens
    }
    
    if api_key.strip():
        config["api_key"] = api_key
    
    return config


async def _load_config_async() -> Dict[str, Any]:
    """Load configuration asynchronously."""
    ui_config = await config_manager.get_ui_config()
    main_config = await config_manager.load_config()
    
    return {
        'ui_config': ui_config,
        'providers': {name: config.dict() for name, config in main_config.providers.items()}
    }


async def _enhance_prompt_async(llm_config: Dict[str, Any], raw_prompt: str) -> Dict[str, Any]:
    """Async wrapper for prompt enhancement."""
    enhancer = PromptEnhancer(llm=llm_config)
    result = await enhancer.enhance_prompt(raw_prompt)
    return {
        'old_prompt': result.old_prompt,
        'enhanced_prompt': result.enhanced_prompt,
        'reason': result.reason,
        'principles_applied': result.principles_applied
    }


async def _compare_prompts_async(
    llm_config: Dict[str, Any], 
    task: str, 
    old_prompt: str, 
    new_prompt: str
) -> Dict[str, Any]:
    """Async wrapper for prompt comparison."""
    comparer = PromptComparer(llm=llm_config)
    result = await comparer.perform_compare(task, old_prompt, new_prompt)
    return {
        'old_prompt_response': result.old_prompt_response,
        'new_prompt_response': result.new_prompt_response,
        'compare': result.compare,
        'performance_metrics': result.performance_metrics
    }


if __name__ == "__main__":
    simple_ui()
