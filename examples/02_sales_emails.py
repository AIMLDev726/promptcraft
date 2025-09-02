import asyncio
import os
from promptcraft import PromptEnhancer

async def main():
    os.environ["ANTHROPIC_API_KEY"] = "your-anthropic-key"
    
    enhancer = PromptEnhancer(provider="anthropic", model="claude-3-sonnet-20240229")
    
    # Need to write emails that actually get responses
    original = "Write a cold email to a potential client"
    
    result = await enhancer.enhance_prompt(original)
    
    print(f"Original: {original}")
    print(f"\nEnhanced: {result.enhanced_prompt}")

if __name__ == "__main__":
    asyncio.run(main())
