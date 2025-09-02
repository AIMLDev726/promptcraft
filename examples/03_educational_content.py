import asyncio
import os
from promptcraft import PromptEnhancer

async def main():
    os.environ["COHERE_API_KEY"] = "your-cohere-key"
    
    enhancer = PromptEnhancer(provider="cohere", model="command")
    
    # Making tutorials that people actually follow
    original = "Create a tutorial on React hooks"
    
    result = await enhancer.enhance_prompt(original)
    
    print(f"Original: {original}")
    print(f"\nEnhanced: {result.enhanced_prompt}")

if __name__ == "__main__":
    asyncio.run(main())
