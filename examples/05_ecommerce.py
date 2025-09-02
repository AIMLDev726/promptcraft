import asyncio
import os
from promptcraft import PromptEnhancer

async def main():
    os.environ["TOGETHER_API_KEY"] = "your-together-key"
    
    enhancer = PromptEnhancer(provider="together", model="togethercomputer/llama-2-70b-chat")
    
    # Making product descriptions that sell
    original = "Write a product description for wireless headphones"
    
    result = await enhancer.enhance_prompt(original)
    
    print(f"Original: {original}")
    print(f"\nEnhanced: {result.enhanced_prompt}")

if __name__ == "__main__":
    asyncio.run(main())
