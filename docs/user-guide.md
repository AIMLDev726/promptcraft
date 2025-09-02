# PromptCraft User Guide

This guide covers everything you need to know to use PromptCraft effectively. We'll start with the basics and work up to advanced techniques.

## Understanding the 5 Principles

PromptCraft is built around five proven principles that make prompts more effective:

### 1. Give Direction
**What it means**: Tell the AI exactly what you want it to do.

**Instead of**: "Write something about dogs"
**Try**: "Write a 200-word informative article about dog training basics for new pet owners"

### 2. Specify Format
**What it means**: Be clear about how you want the output structured.

**Instead of**: "List the benefits of exercise"
**Try**: "Create a bulleted list of 5 exercise benefits, with each benefit explained in exactly one sentence"

### 3. Provide Examples
**What it means**: Show the AI what good output looks like.

**Instead of**: "Write a social media post"
**Try**: "Write a social media post like this example: 'Just tried the new coffee shop downtown ☕ The atmosphere is cozy and the barista knows everyone's name. Perfect spot for morning meetings! #LocalBusiness #CoffeeLovers'"

### 4. Evaluate Quality
**What it means**: Set criteria for what makes a good response.

**Instead of**: "Write a product review"
**Try**: "Write a helpful product review that mentions specific features, compares to alternatives, and rates usability from 1-10"

### 5. Divide and Conquer
**What it means**: Break complex tasks into smaller, manageable parts.

**Instead of**: "Create a marketing campaign"
**Try**: "Step 1: Identify the target audience. Step 2: Create three key messages. Step 3: Choose appropriate channels for each message"

## Core Features

### Prompt Enhancement

The heart of PromptCraft is making your prompts better automatically:

```python
from promptcraft import PromptEnhancer

enhancer = PromptEnhancer(provider="openai", model="gpt-4")

# Enhance a prompt using specific principles
result = await enhancer.enhance_prompt(
    "Write an email",
    principles=["Give Direction", "Specify Format"]
)

print(result.enhanced_prompt)
# Output: "Write a professional email to a client updating them on project progress. 
# Include: 1) Greeting with client name, 2) Brief project summary, 3) Current status 
# with specific milestones completed, 4) Next steps with timeline, 5) Professional closing."
```

### Prompt Comparison

Test different approaches to see what works best:

```python
from promptcraft import PromptComparer

comparer = PromptComparer(provider="openai")

# Compare two different prompts
results = await comparer.compare_prompts([
    "Write a product description",
    "Write a compelling product description that highlights benefits and addresses customer concerns"
])

for result in results:
    print(f"Prompt: {result.prompt}")
    print(f"Quality Score: {result.quality_score}")
    print(f"Response: {result.response}")
```

### Configuration Management

PromptCraft uses YAML configuration files that are easy to customize:

```python
from promptcraft import Config

# Load your custom configuration
config = Config.from_file("my_config.yaml")

# Or create one programmatically
config = Config({
    "providers": {
        "openai": {
            "api_key": "your-key",
            "default_model": "gpt-4"
        }
    }
})
```

## Working with Different AI Providers

PromptCraft works with multiple AI services:

### OpenAI (GPT-3.5, GPT-4)
```python
enhancer = PromptEnhancer(provider="openai", model="gpt-4")
```

### Anthropic (Claude)
```python
enhancer = PromptEnhancer(provider="anthropic", model="claude-3-haiku-20240307")
```

### Google (Gemini)
```python
enhancer = PromptEnhancer(provider="google", model="gemini-pro")
```

### Multiple Providers at Once
```python
# Compare results across different AI models
comparer = PromptComparer()
results = await comparer.compare_across_providers(
    prompt="Explain quantum computing simply",
    providers=["openai", "anthropic", "google"]
)
```

## Advanced Features

### Custom Enhancement Rules

You can create your own enhancement patterns:

```python
custom_principles = [
    {
        "name": "Add Personality",
        "description": "Make the response more engaging",
        "template": "Write in a friendly, conversational tone"
    }
]

result = await enhancer.enhance_prompt(
    "Explain machine learning",
    custom_principles=custom_principles
)
```

### Batch Processing

Process multiple prompts efficiently:

```python
prompts = [
    "Write a welcome email",
    "Create a FAQ answer",
    "Draft a product announcement"
]

results = await enhancer.enhance_batch(prompts)
for result in results:
    print(f"Original: {result.original}")
    print(f"Enhanced: {result.enhanced_prompt}")
```

### Quality Metrics

Get detailed feedback on prompt quality:

```python
metrics = await enhancer.analyze_quality("Write a summary")

print(f"Clarity Score: {metrics.clarity}")
print(f"Specificity Score: {metrics.specificity}")
print(f"Suggestions: {metrics.suggestions}")
```

## Using the Web Interface

The Streamlit UI provides an easy way to work with PromptCraft visually:

### Launch the Interface
```bash
python run_ui.py
```

### Main Features
- **Prompt Enhancement**: Paste your prompt and see improvements instantly
- **Side-by-Side Comparison**: Test multiple versions of your prompt
- **History**: Keep track of your best prompts
- **Export**: Save results to files for later use

### Tips for the Web Interface
- Use the "Quick Enhance" button for fast improvements
- Try the "Advanced Mode" for custom principle selection
- Save successful prompts using the bookmark feature
- Use the comparison view to A/B test different approaches

## Real-World Workflows

### Content Creation Workflow
1. Start with a basic content idea
2. Use "Give Direction" to specify the content type
3. Add "Specify Format" for structure requirements
4. Include examples of your brand voice
5. Test with the comparer to refine

### Customer Support Workflow
1. Identify the common customer question
2. Use "Divide and Conquer" to break down the solution
3. Add "Specify Format" for consistent responses
4. Include "Provide Examples" of good support interactions
5. Test responses for helpfulness and clarity

### Marketing Copy Workflow
1. Define your target audience clearly
2. Use "Give Direction" to specify the marketing goal
3. Add "Provide Examples" of successful campaigns
4. Use "Evaluate Quality" to set conversion criteria
5. Compare different approaches with A/B testing

## Performance Tips

### For Speed
- Use `gpt-3.5-turbo` for faster responses
- Process prompts in batches when possible
- Cache frequently used enhancements

### For Quality
- Use `gpt-4` for complex enhancement tasks
- Combine multiple principles for better results
- Test prompts with real data before production use

### For Cost Efficiency
- Start with cheaper models for initial testing
- Use prompt caching for repeated tasks
- Monitor your API usage regularly

## Common Patterns

### Email Templates
```python
email_prompt = await enhancer.enhance_prompt(
    "Write a follow-up email",
    principles=["Give Direction", "Specify Format", "Provide Examples"]
)
```

### Content Generation
```python
content_prompt = await enhancer.enhance_prompt(
    "Create a blog post",
    principles=["Give Direction", "Specify Format", "Divide and Conquer"]
)
```

### Data Analysis
```python
analysis_prompt = await enhancer.enhance_prompt(
    "Analyze this data",
    principles=["Give Direction", "Specify Format", "Evaluate Quality"]
)
```

## Next Steps

- **[Try the Examples](examples.md)** - See PromptCraft in action with real scenarios
- **[Learn Best Practices](best-practices.md)** - Get expert tips for better results
- **[Check the API Reference](api-reference.md)** - Detailed technical documentation

---

*Having trouble? Check our [Troubleshooting Guide](troubleshooting.md) for help.*
