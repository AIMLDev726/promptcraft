import asyncio
import os
from promptcraft import PromptEnhancer

async def main():
    os.environ["GOOGLE_API_KEY"] = "your-google-key"
    
    enhancer = PromptEnhancer(provider="google", model="gemini-pro")
    
    # Writing newsletters that people read
    original = "Write a newsletter about industry trends"
    
    result = await enhancer.enhance_prompt(original)
    
    print(f"Original: {original}")
    print(f"\nEnhanced: {result.enhanced_prompt}")

if __name__ == "__main__":
    asyncio.run(main())
