import asyncio
import os
from promptcraft import PromptEnhancer, config_manager

async def main():
    os.environ["OPENAI_API_KEY"] = "your-openai-key"
    await config_manager.load_config()
    
    enhancer = PromptEnhancer(provider="openai", model="gpt-4")
    
    # What I actually need for my blog
    original = "Write a blog post about sustainable fashion"
    
    result = await enhancer.enhance_prompt(original)
    
    print(f"Original: {original}")
    print(f"\nEnhanced: {result.enhanced_prompt}")

if __name__ == "__main__":
    asyncio.run(main())
