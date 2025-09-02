import asyncio
import os
from promptcraft import PromptEnhancer

async def main():
    os.environ["AWS_ACCESS_KEY_ID"] = "your-aws-key"
    os.environ["AWS_SECRET_ACCESS_KEY"] = "your-aws-secret"
    
    enhancer = PromptEnhancer(provider="bedrock", model="anthropic.claude-v2")
    
    # Creating proposals that win clients
    original = "Write a project proposal for a web development client"
    
    result = await enhancer.enhance_prompt(original)
    
    print(f"Original: {original}")
    print(f"\nEnhanced: {result.enhanced_prompt}")

if __name__ == "__main__":
    asyncio.run(main())
