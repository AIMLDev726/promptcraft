import asyncio
import os
from promptcraft import PromptEnhancer

async def main():
    # Using local Ollama for privacy
    enhancer = PromptEnhancer(provider="ollama", model="llama2")
    
    # Need help with job applications
    original = "Write a cover letter for a software engineer position"
    
    result = await enhancer.enhance_prompt(original)
    
    print(f"Original: {original}")
    print(f"\nEnhanced: {result.enhanced_prompt}")

if __name__ == "__main__":
    asyncio.run(main())
