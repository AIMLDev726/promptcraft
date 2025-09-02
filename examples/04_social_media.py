import asyncio
import os
from promptcraft import PromptEnhancer

async def main():
    os.environ["FIREWORKS_API_KEY"] = "your-fireworks-key"
    
    enhancer = PromptEnhancer(provider="fireworks", model="accounts/fireworks/models/llama-v2-70b-chat")
    
    # Need engaging social media posts
    original = "Write an Instagram post about my coffee shop"
    
    result = await enhancer.enhance_prompt(original)
    
    print(f"Original: {original}")
    print(f"\nEnhanced: {result.enhanced_prompt}")

if __name__ == "__main__":
    asyncio.run(main())
