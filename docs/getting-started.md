# Getting Started with PromptCraft

Welcome! This guide will get you up and running with PromptCraft in just a few minutes.

## What is PromptCraft?

PromptCraft is a Python library that helps you write better prompts for AI language models. Think of it as your personal assistant for creating clear, effective instructions that get you better results from AI.

## Installation

You'll need Python 3.8 or newer. Here's how to get started:

### Step 1: Download PromptCraft
```bash
# Clone the repository
git clone https://github.com/AIMLDev726/promptcraft.git
cd promptcraft

# Install the required packages
pip install -r requirements.txt
```

### Step 2: Set Up Your API Keys
You'll need an API key from at least one AI provider. The most common choice is OpenAI:

1. Go to [OpenAI's website](https://openai.com) and create an account
2. Get your API key from the dashboard
3. Create a file called `.env` in the PromptCraft folder
4. Add your key like this:
   ```
   OPENAI_API_KEY=your-key-here
   ```

### Step 3: Test Your Installation
Try this simple example:

```python
import asyncio
from promptcraft import PromptEnhancer

async def test_promptcraft():
    enhancer = PromptEnhancer(provider="openai", model="gpt-3.5-turbo")
    
    # Let's improve a basic prompt
    result = await enhancer.enhance_prompt("Write a summary")
    
    print("Original:", "Write a summary")
    print("Enhanced:", result.enhanced_prompt)
    print("Why it's better:", result.reason)

# Run the test
asyncio.run(test_promptcraft())
```

If this works, you're all set!

## Your First Real Example

Let's say you want to write better product descriptions. Here's how PromptCraft can help:

```python
import asyncio
from promptcraft import PromptEnhancer

async def improve_product_prompt():
    enhancer = PromptEnhancer(provider="openai")
    
    # Your original prompt
    basic_prompt = "Write a product description"
    
    # Let PromptCraft make it better
    result = await enhancer.enhance_prompt(
        basic_prompt,
        principles=["Give Direction", "Specify Format", "Provide Examples"]
    )
    
    print("Before:")
    print(basic_prompt)
    print("\nAfter:")
    print(result.enhanced_prompt)

asyncio.run(improve_product_prompt())
```

This will transform your vague prompt into something specific and actionable!

## Using the Web Interface

If you prefer a visual interface, PromptCraft comes with a beautiful web app:

```bash
python run_ui.py
```

Then open your browser to `http://localhost:8501`. You can:
- Type in your prompts and see improvements instantly
- Compare different versions side-by-side
- Save your best prompts for later use

## What's Next?

Now that you're set up, here are some great next steps:

1. **[Read the User Guide](user-guide.md)** - Learn about all the features
2. **[Try the Examples](examples.md)** - See real-world use cases
3. **[Learn Best Practices](best-practices.md)** - Get expert tips

## Common First-Time Issues

**"I get an authentication error"**
- Double-check your API key in the `.env` file
- Make sure you have credits in your OpenAI account

**"The installation failed"**
- Try upgrading pip: `pip install --upgrade pip`
- Make sure you're using Python 3.8 or newer

**"It's running slowly"**
- Start with cheaper models like `gpt-3.5-turbo`
- Check your internet connection

Need more help? Check our [Troubleshooting Guide](troubleshooting.md).

---

*Ready to write better prompts? The [User Guide](user-guide.md) is your next stop!*
