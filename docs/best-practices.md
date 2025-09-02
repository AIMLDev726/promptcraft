# Best Practices for PromptCraft

These tips come from real users who've successfully improved their AI results with PromptCraft. Learn from their experience to get better results faster.

## Getting Started Right

### Start Small, Think Big
**What experts do**: They begin with one simple prompt improvement, then scale up.

**Example**: 
```python
# Don't start here:
complex_prompt = "Create a comprehensive marketing strategy with social media calendar, email sequences, blog content plan, and conversion optimization tactics"

# Start here instead:
simple_start = "Write a compelling social media post about our new product"
```

**Why it works**: You learn the tool without overwhelming yourself or the AI.

### Pick the Right Principles for Your Goal

**For Creative Content**: Use "Provide Examples" + "Give Direction"
**For Business Writing**: Use "Specify Format" + "Evaluate Quality"  
**For Complex Tasks**: Use "Divide and Conquer" + "Give Direction"
**For Consistency**: Use "Specify Format" + "Provide Examples"

## Principle-Specific Tips

### Give Direction - Be Specific Without Being Restrictive

**Good Examples**:
```python
# Specific but flexible
"Write a professional email to a potential client introducing our web design services"

# Includes context
"Create a product description for premium headphones targeting audiophiles and music producers"

# Sets clear boundaries
"Write a 500-word blog post explaining machine learning for small business owners with no technical background"
```

**Avoid**:
```python
# Too vague
"Write something about our company"

# Too restrictive
"Write exactly 247 words using these exact phrases in this exact order..."
```

### Specify Format - Templates That Actually Work

**Proven Formats**:

**For Business Emails**:
```
Structure: Greeting + Purpose + Details + Next Steps + Professional Close
Length: 3-4 paragraphs maximum
Tone: Professional but approachable
```

**For Product Descriptions**:
```
Format: Hook + 3 Key Benefits + Technical Details + Call-to-Action
Length: 100-150 words
Include: Price range, availability, warranty info
```

**For Social Media**:
```
Structure: Attention-grabbing opener + Value statement + Call-to-action
Length: Platform-appropriate (Twitter: 280 chars, LinkedIn: 1300 chars)
Include: Relevant hashtags (3-5 max)
```

### Provide Examples - Show, Don't Just Tell

**Effective Example Strategies**:

**Multiple Examples for Variety**:
```python
prompt = """
Write a customer testimonial like these examples:

Example 1: "This software saved our team 10 hours per week. The automation features are exactly what we needed for our workflow."

Example 2: "I was skeptical at first, but after using it for a month, I can't imagine going back to our old system. The support team is fantastic too."

Example 3: "Simple to set up, powerful features, and great value. Highly recommend for any growing business."
"""
```

**Style Examples**:
```python
prompt = """
Write in this conversational, expert tone:

"Here's the thing about email marketing - most people think it's about sending more emails. It's not. It's about sending the RIGHT emails to the RIGHT people at the RIGHT time. Once you understand this, everything changes."
"""
```

### Evaluate Quality - Set Measurable Standards

**Good Quality Criteria**:
```python
quality_criteria = """
Evaluate responses based on:
1. Clarity (1-10): Is the message immediately understandable?
2. Actionability (1-10): Does it tell the reader exactly what to do?
3. Persuasiveness (1-10): Would this convince the target audience?
4. Brand alignment (1-10): Does it sound like our company voice?
Overall score must be 7+ to be acceptable.
"""
```

### Divide and Conquer - Breaking Down Complex Tasks

**Smart Task Division**:
```python
# Instead of: "Create a marketing campaign"
# Break it down:

step_1 = "Identify the target audience and their main pain points"
step_2 = "Create 3 key messages that address these pain points"  
step_3 = "Choose the best channels to reach this audience"
step_4 = "Draft specific content for each chosen channel"
```

## Advanced Techniques

### Prompt Chaining for Complex Projects

```python
import asyncio
from promptcraft import PromptEnhancer

async def chain_prompts():
    enhancer = PromptEnhancer(provider="openai")
    
    # Step 1: Research phase
    research_prompt = await enhancer.enhance_prompt(
        "Research competitors in the fitness app market",
        principles=["Give Direction", "Specify Format"]
    )
    
    # Step 2: Strategy phase (uses research results)
    strategy_prompt = await enhancer.enhance_prompt(
        "Based on competitor research, create a unique positioning strategy",
        principles=["Give Direction", "Evaluate Quality"]
    )
    
    # Step 3: Content creation (uses strategy)
    content_prompt = await enhancer.enhance_prompt(
        "Create marketing content based on positioning strategy",
        principles=["Specify Format", "Provide Examples"]
    )
    
    return research_prompt, strategy_prompt, content_prompt

# Each step builds on the previous one
asyncio.run(chain_prompts())
```

### Context-Aware Enhancement

**Include Your Business Context**:
```python
context = """
Company: Eco-friendly cleaning products startup
Audience: Health-conscious parents, ages 25-45
Brand voice: Knowledgeable but approachable, science-backed but not technical
Key differentiator: Plant-based formulas that actually work
"""

enhanced = await enhancer.enhance_prompt(
    "Write a product announcement email",
    context=context,
    principles=["Give Direction", "Specify Format"]
)
```

### Cross-Model Testing

```python
import asyncio
from promptcraft import PromptComparer

async def test_across_models():
    comparer = PromptComparer()
    
    # Test the same enhanced prompt across different AI models
    prompt = "Your PromptCraft-enhanced prompt here"
    
    results = await comparer.compare_across_providers(
        prompt=prompt,
        providers=["openai", "anthropic", "google"]
    )
    
    # Find which model works best for your use case
    for result in results:
        print(f"Provider: {result.provider}")
        print(f"Quality: {result.quality_score}")
        print(f"Style fit: {result.style_match}")  # Your custom metric

asyncio.run(test_across_models())
```

## Common Mistakes and Solutions

### Mistake: Making Prompts Too Long

**Problem**: "My enhanced prompts are becoming paragraphs"

**Solution**: Use the hierarchy approach
```python
# Primary instruction (most important)
"Write a professional LinkedIn post announcing our company milestone"

# Secondary details (important but not critical)  
"Include: employee appreciation, company growth numbers, future goals"

# Tertiary guidelines (nice to have)
"Tone: Proud but humble, Length: 200-300 words, Include: relevant hashtags"
```

### Mistake: Over-Engineering Simple Tasks

**Problem**: "I'm using all 5 principles for everything"

**Solution**: Match principles to complexity
```python
# Simple task - use 1-2 principles
"Write a thank you email" + "Give Direction"

# Medium task - use 2-3 principles  
"Create a product description" + "Give Direction" + "Specify Format"

# Complex task - use 3-4 principles
"Develop a content strategy" + "Give Direction" + "Divide and Conquer" + "Evaluate Quality"
```

### Mistake: Ignoring Your Audience

**Problem**: "The AI output doesn't match my audience"

**Solution**: Always include audience context
```python
# Weak
"Write a software tutorial"

# Strong  
"Write a software tutorial for small business owners who are not tech-savvy but want to save time on administrative tasks"
```

### Mistake: Not Testing Results

**Problem**: "I assume the enhanced prompt is better"

**Solution**: Always compare
```python
from promptcraft import PromptComparer

# Test original vs enhanced
comparison = await comparer.compare_prompts([
    "Your original prompt",
    "Your enhanced prompt"  
])

# Look for actual improvement in quality scores
```

## Industry-Specific Best Practices

### E-commerce
- **Always include**: Product benefits, social proof, urgency
- **Test**: Different price presentation formats
- **Focus on**: Customer objection handling

### SaaS/Software
- **Always include**: Specific use cases, ROI metrics, integration info
- **Test**: Technical vs benefit-focused language
- **Focus on**: Problem-solution fit

### Professional Services
- **Always include**: Credentials, process overview, client outcomes
- **Test**: Formal vs conversational tone
- **Focus on**: Trust-building and expertise demonstration

### Content Marketing
- **Always include**: Audience pain points, actionable advice, clear takeaways
- **Test**: Different content angles and formats
- **Focus on**: Value delivery and engagement

## Performance Optimization

### Speed Tips
```python
# Use batch processing for multiple prompts
prompts = ["prompt1", "prompt2", "prompt3"]
results = await enhancer.enhance_batch(prompts)

# Cache frequently used enhancements
from functools import lru_cache

@lru_cache(maxsize=100)
def get_enhanced_template(base_prompt, principles):
    # Your enhancement logic here
    pass
```

### Cost Management
```python
# Start with cheaper models for testing
test_enhancer = PromptEnhancer(provider="openai", model="gpt-3.5-turbo")

# Use expensive models only for final versions
production_enhancer = PromptEnhancer(provider="openai", model="gpt-4")
```

### Quality Assurance
```python
# Set minimum quality thresholds
min_quality = 7

result = await enhancer.enhance_prompt(prompt)
if result.quality_score < min_quality:
    # Try different principles or approaches
    result = await enhancer.enhance_prompt(
        prompt, 
        principles=["Give Direction", "Provide Examples", "Specify Format"]
    )
```

## Building Your Prompt Library

### Create Reusable Templates

```python
# Email templates
email_templates = {
    "welcome": "Write a welcome email for new {customer_type} that includes {key_info} and guides them to {next_action}",
    "follow_up": "Create a follow-up email for {situation} that addresses {concern} and offers {solution}",
    "announcement": "Draft an announcement email about {news} that emphasizes {benefit} and includes {call_to_action}"
}

# Social media templates  
social_templates = {
    "product_launch": "Create a {platform} post announcing {product} that highlights {main_benefit} and includes appropriate hashtags",
    "behind_scenes": "Write a {platform} post showing {process} that demonstrates {company_value} in an authentic way",
    "customer_feature": "Draft a {platform} post featuring {customer_story} that showcases {product_benefit} and encourages engagement"
}
```

### Version Control Your Best Prompts

```python
# Keep track of what works
successful_prompts = {
    "v1.0": "Original prompt that worked well",
    "v1.1": "Enhanced with Give Direction principle",  
    "v1.2": "Added Specify Format - 15% better response quality",
    "v2.0": "Complete rewrite using Divide and Conquer - 30% improvement"
}
```

## Measuring Success

### Key Metrics to Track

**Response Quality**: Use PromptCraft's built-in scoring
**Consistency**: How similar are responses across multiple runs?
**Efficiency**: Time saved compared to manual prompt writing
**Business Impact**: Conversion rates, engagement, customer satisfaction

### Setting Up A/B Tests

```python
import asyncio
from promptcraft import PromptComparer

async def business_ab_test():
    comparer = PromptComparer(provider="openai")
    
    # Test business-critical prompts
    email_versions = [
        "Control: Your current email prompt",
        "Test A: PromptCraft enhanced version",
        "Test B: Alternative PromptCraft approach"
    ]
    
    results = await comparer.compare_prompts(email_versions)
    
    # Implement the winner in your business process
    winner = max(results, key=lambda x: x.quality_score)
    print(f"Winning prompt: {winner.prompt}")
    print(f"Expected improvement: {winner.quality_score - results[0].quality_score} points")

asyncio.run(business_ab_test())
```

## Your Prompt Improvement Workflow

1. **Start with purpose**: What specific outcome do you need?
2. **Choose principles**: Which 1-3 principles fit your goal?
3. **Enhance with PromptCraft**: Let the tool do the heavy lifting
4. **Test and compare**: Use PromptComparer to validate improvement
5. **Refine if needed**: Adjust based on results
6. **Document success**: Save working prompts for future use
7. **Scale gradually**: Apply learnings to similar tasks

## Getting Help

**Join the Community**: Share your best practices and learn from others
**Check Examples**: Look at real-world use cases in the `/examples` folder
**Read the Docs**: Deep dive into specific features you need
**Experiment**: The best practices come from trying things yourself

Remember: The goal isn't perfect prompts - it's prompts that consistently get you better results than you had before.

---

*Ready to put these practices to work? Start with our [Examples & Tutorials](examples.md) for hands-on practice.*
