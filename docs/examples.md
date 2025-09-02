# Examples & Tutorials

Learn PromptCraft through hands-on examples that you can try right now. Each example includes the complete code and explains why it works.

## Quick Start Examples

### Example 1: Improve a Basic Email Prompt

**The Problem**: You need to write better emails but your prompts are too vague.

```python
import asyncio
from promptcraft import PromptEnhancer

async def improve_email():
    enhancer = PromptEnhancer(provider="openai", model="gpt-3.5-turbo")
    
    # Your original prompt
    original = "Write an email to a customer"
    
    # Enhance it with PromptCraft
    result = await enhancer.enhance_prompt(
        original,
        principles=["Give Direction", "Specify Format"]
    )
    
    print("BEFORE:")
    print(original)
    print("\nAFTER:")
    print(result.enhanced_prompt)
    print("\nWHY IT'S BETTER:")
    print(result.reason)

# Try it now!
asyncio.run(improve_email())
```

**What you'll see**: Your vague prompt becomes specific with clear structure and purpose.

### Example 2: Compare Different Approaches

**The Problem**: You want to test which prompt style works better.

```python
import asyncio
from promptcraft import PromptComparer

async def test_approaches():
    comparer = PromptComparer(provider="openai")
    
    prompts_to_test = [
        "Write a product description for running shoes",
        "Write a compelling product description for running shoes that focuses on performance benefits and comfort features",
        "Create a product description for running shoes that addresses common customer concerns about durability, fit, and value"
    ]
    
    results = await comparer.compare_prompts(prompts_to_test)
    
    print("COMPARISON RESULTS:")
    for i, result in enumerate(results, 1):
        print(f"\nApproach {i}:")
        print(f"Prompt: {result.prompt}")
        print(f"Quality Score: {result.quality_score}/10")
        print(f"Sample Response: {result.response[:100]}...")

asyncio.run(test_approaches())
```

**What you'll learn**: How different prompt styles affect the quality and focus of AI responses.

## Real-World Scenarios

### Scenario 1: Content Marketing Team

**Your Job**: Create social media posts that engage your audience.

```python
import asyncio
from promptcraft import PromptEnhancer

async def social_media_posts():
    enhancer = PromptEnhancer(provider="openai")
    
    # Start with what most people write
    basic_prompt = "Write a social media post about our new product"
    
    # Use PromptCraft to make it better
    enhanced = await enhancer.enhance_prompt(
        basic_prompt,
        principles=["Give Direction", "Specify Format", "Provide Examples"]
    )
    
    print("Your Enhanced Prompt:")
    print(enhanced.enhanced_prompt)
    
    # Now let's see what the AI creates with this better prompt
    # (You would use your preferred AI service here)

asyncio.run(social_media_posts())
```

**Real Result Example**:
```
Enhanced Prompt: "Write an engaging Instagram post announcing our new eco-friendly water bottle. Include: 1) A hook that mentions the environmental benefit, 2) Three key product features, 3) A call-to-action with our website, 4) Relevant hashtags. Tone should be enthusiastic but informative. Example style: 'Game-changer alert! 🌍 Our new bottle saves 300 plastic bottles per year. Features: leak-proof design, keeps drinks cold for 24hrs, made from recycled materials. Ready to make a difference? Shop now at [website] #EcoFriendly #Sustainability #ZeroWaste'"
```

### Scenario 2: Customer Support Manager

**Your Job**: Create consistent, helpful responses to customer inquiries.

```python
import asyncio
from promptcraft import PromptEnhancer

async def customer_support():
    enhancer = PromptEnhancer(provider="openai")
    
    # Common situation: handling refund requests
    support_prompt = "Respond to a customer asking for a refund"
    
    enhanced = await enhancer.enhance_prompt(
        support_prompt,
        principles=["Give Direction", "Specify Format", "Provide Examples", "Evaluate Quality"]
    )
    
    print("Your Customer Support Template:")
    print(enhanced.enhanced_prompt)

asyncio.run(customer_support())
```

**Why This Works**: Your support team gets consistent, professional responses that address customer concerns systematically.

### Scenario 3: Small Business Owner

**Your Job**: Write product descriptions that actually sell.

```python
import asyncio
from promptcraft import PromptEnhancer, PromptComparer

async def product_descriptions():
    enhancer = PromptEnhancer(provider="openai")
    comparer = PromptComparer(provider="openai")
    
    # Test different approaches for your handmade jewelry business
    approaches = [
        "Write a product description for handmade earrings",
        "Write a compelling product description for handmade silver earrings that highlights craftsmanship and uniqueness",
    ]
    
    # First, enhance the basic prompt
    enhanced = await enhancer.enhance_prompt(approaches[0])
    approaches.append(enhanced.enhanced_prompt)
    
    # Then compare all approaches
    results = await comparer.compare_prompts(approaches)
    
    print("WHICH APPROACH WORKS BEST?")
    for i, result in enumerate(results, 1):
        print(f"\nApproach {i}: Quality Score {result.quality_score}/10")
        print(f"Prompt: {result.prompt[:100]}...")

asyncio.run(product_descriptions())
```

**Business Impact**: Higher conversion rates because your descriptions address what customers actually care about.

## Step-by-Step Tutorials

### Tutorial 1: Building a Content Calendar Prompt

**Goal**: Create a prompt that generates a month's worth of content ideas.

**Step 1**: Start Basic
```python
original = "Create content ideas for my business"
```

**Step 2**: Add Direction
```python
# Tell the AI exactly what kind of business and content
enhanced_v1 = "Create 30 content ideas for a small bakery's social media, focusing on behind-the-scenes content, seasonal items, and customer features"
```

**Step 3**: Specify Format
```python
# Structure the output clearly
enhanced_v2 = "Create 30 content ideas for a small bakery's social media. Format as: Week 1: [5 ideas], Week 2: [5 ideas], etc. Each idea should include: content type (photo/video/story), subject, and suggested caption starter."
```

**Step 4**: Provide Examples
```python
# Show what good content looks like
enhanced_v3 = """Create 30 content ideas for a small bakery's social media. Format as weekly blocks with 5 ideas each.

Example format:
Week 1:
1. [Photo] Fresh croissants coming out of oven - "Good morning! These buttery croissants are..."
2. [Video] Baker kneading dough - "Watch the magic happen as we prepare tomorrow's..."

Include content types: behind-the-scenes, seasonal items, customer features, product highlights, and baking tips."""
```

**Step 5**: Test with PromptCraft
```python
import asyncio
from promptcraft import PromptEnhancer

async def content_calendar():
    enhancer = PromptEnhancer(provider="openai")
    
    result = await enhancer.enhance_prompt(
        "Create content ideas for my business",
        principles=["Give Direction", "Specify Format", "Provide Examples", "Divide and Conquer"]
    )
    
    print("Your Optimized Content Calendar Prompt:")
    print(result.enhanced_prompt)

asyncio.run(content_calendar())
```

### Tutorial 2: Email Marketing Campaign

**Goal**: Generate email sequences that convert subscribers into customers.

**Complete Example**:
```python
import asyncio
from promptcraft import PromptEnhancer, PromptComparer

async def email_campaign():
    enhancer = PromptEnhancer(provider="openai")
    
    # Start with a business need
    campaign_goal = "Create an email sequence to sell online courses"
    
    # Enhance using multiple principles
    enhanced = await enhancer.enhance_prompt(
        campaign_goal,
        principles=["Give Direction", "Specify Format", "Provide Examples", "Divide and Conquer"]
    )
    
    print("Your Email Campaign Blueprint:")
    print(enhanced.enhanced_prompt)
    
    # Now compare different email types within the sequence
    comparer = PromptComparer(provider="openai")
    email_types = [
        enhanced.enhanced_prompt + " - Focus on the welcome email",
        enhanced.enhanced_prompt + " - Focus on the value-building email",
        enhanced.enhanced_prompt + " - Focus on the sales email"
    ]
    
    comparison = await comparer.compare_prompts(email_types)
    
    print("\nEMAIL TYPE COMPARISON:")
    for result in comparison:
        print(f"Focus: {result.prompt.split(' - Focus on ')[-1]}")
        print(f"Quality: {result.quality_score}/10")
        print("---")

asyncio.run(email_campaign())
```

## Industry-Specific Examples

### E-commerce Store
```python
# Product descriptions that convert
ecommerce_prompt = "Create a product description for [product] that addresses common customer objections, highlights unique selling points, and includes social proof elements. Format with bullet points for features and a compelling call-to-action."
```

### Software Company
```python
# Documentation that users actually read
docs_prompt = "Write user-friendly documentation for [feature] that includes: step-by-step instructions with screenshots, common troubleshooting issues, and real-world use case examples. Write for users with basic technical knowledge."
```

### Restaurant
```python
# Menu descriptions that make mouths water
menu_prompt = "Write an appetizing menu description for [dish] that highlights key ingredients, cooking method, and flavor profile. Include dietary information and suggested pairings. Keep to 2-3 sentences maximum."
```

### Consulting Firm
```python
# Proposals that win clients
proposal_prompt = "Create a consulting proposal section for [service] that demonstrates clear value, includes specific deliverables with timelines, addresses potential client concerns, and ends with a confident call-to-action."
```

## Testing Your Results

### Quality Checklist
After using PromptCraft, ask yourself:
- ✅ Is the output specific to my needs?
- ✅ Does it include all necessary information?
- ✅ Would someone else understand exactly what to do?
- ✅ Does it match my brand voice/style?
- ✅ Is the format easy to use?

### A/B Testing Your Prompts
```python
import asyncio
from promptcraft import PromptComparer

async def test_versions():
    comparer = PromptComparer(provider="openai")
    
    # Test your enhanced prompt against your original
    versions = [
        "Your original prompt",
        "Your PromptCraft-enhanced version"
    ]
    
    results = await comparer.compare_prompts(versions)
    
    print("WINNER:")
    best = max(results, key=lambda x: x.quality_score)
    print(f"Prompt: {best.prompt}")
    print(f"Score: {best.quality_score}/10")

asyncio.run(test_versions())
```

## Your Next Challenge

Pick one of these challenges and try it with PromptCraft:

1. **Blog Post Challenge**: Create a prompt that generates engaging blog posts for your industry
2. **Email Challenge**: Build an email template that works for different customer segments
3. **Social Media Challenge**: Develop prompts for a week's worth of social content
4. **Sales Challenge**: Create a prompt that generates compelling sales copy
5. **Support Challenge**: Build a prompt that handles common customer questions

## Getting Stuck? Common Solutions

**"My enhanced prompts are too long"**
- Focus on one principle at a time
- Use the "Divide and Conquer" approach to break things down

**"The AI isn't understanding what I want"**
- Add more specific examples
- Use the "Specify Format" principle more clearly

**"Results are inconsistent"**
- Test with the PromptComparer to find the most reliable version
- Add quality criteria to your prompts

Ready to dive deeper? Check out our [Best Practices Guide](best-practices.md) for expert tips!

---

*Want to see more examples? Look in the `examples/` folder of your PromptCraft installation for complete, runnable code samples.*
