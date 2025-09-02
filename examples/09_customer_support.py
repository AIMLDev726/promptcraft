import asyncio
import os
from promptcraft import PromptEnhancer, PromptComparer

async def main():
    os.environ["NVIDIA_API_KEY"] = "your-nvidia-key"
    
    enhancer = PromptEnhancer(provider="nvidia", model="nvidia/llama2-70b")
    comparer = PromptComparer(provider="nvidia", model="nvidia/llama2-70b")
    
    # Testing which prompt works better for customer support
    original = "Help a customer with a refund request"
    
    enhanced_result = await enhancer.enhance_prompt(original)
    
    # Compare the two approaches
    comparison = await comparer.perform_compare(
        task="Customer support response",
        old_prompt=original,
        new_prompt=enhanced_result.enhanced_prompt
    )
    
    print(f"Original: {original}")
    print(f"\nEnhanced: {enhanced_result.enhanced_prompt}")
    print(f"\nComparison shows enhanced version is: {comparison.analysis}")

if __name__ == "__main__":
    asyncio.run(main())
