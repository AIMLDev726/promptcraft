import asyncio
import os
from promptcraft import PromptEnhancer

async def main():
    os.environ["AI21_API_KEY"] = "your-ai21-key"
    
    enhancer = PromptEnhancer(provider="ai21", model="j2-ultra")
    
    # Creating content for my YouTube channel
    original = "Write a script for a tech review video"
    
    result = await enhancer.enhance_prompt(original)
    
    print(f"Original: {original}")
    print(f"\nEnhanced: {result.enhanced_prompt}")

if __name__ == "__main__":
    asyncio.run(main())
