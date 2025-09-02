# PromptCraft 🎨

**Write better prompts for AI in minutes, not hours.**

PromptCraft helps you transform vague AI prompts into clear, effective instructions that get you better results every time. Whether you're writing emails, creating content, or building AI-powered applications, PromptCraft makes your prompts work harder for you.

## Why PromptCraft?

Instead of guessing what might work with AI, PromptCraft uses five proven principles that professional prompt engineers rely on:

- **Give Direction** - Tell the AI exactly what you want
- **Specify Format** - Get consistent, structured output
- **Provide Examples** - Show the AI your style and approach
- **Evaluate Quality** - Set standards and measure success
- **Divide and Conquer** - Break complex tasks into manageable steps

## What You Get

- **Instant Prompt Improvements**: Transform basic prompts into detailed, effective instructions
- **Multiple AI Support**: Works with OpenAI, Anthropic, Google, and other major providers
- **Side-by-Side Testing**: Compare different approaches to find what works best
- **Beautiful Web Interface**: Easy-to-use visual tool for prompt enhancement
- **Real Examples**: Learn from working examples across different industries

## Get Started in 2 Minutes

### 1. Install PromptCraft
```bash
# Download the project
git clone https://github.com/AIMLDev726/promptcraft.git
cd promptcraft

# Install everything you need
pip install -r requirements.txt
```

### 2. Add Your AI Provider Key
```bash
# Create your environment file
echo "OPENAI_API_KEY=your-key-here" > .env
```

### 3. Try Your First Enhancement
```python
import asyncio
from promptcraft import PromptEnhancer

async def improve_my_prompt():
    enhancer = PromptEnhancer(provider="openai")
    
    # Start with something basic
    basic = "Write an email to customers"
    
    # Let PromptCraft make it better
    result = await enhancer.enhance_prompt(basic)
    
    print("Before:", basic)
    print("After:", result.enhanced_prompt)
    print("Why it's better:", result.reason)

asyncio.run(improve_my_prompt())
```

### 4. Use the Visual Interface
```bash
python run_ui.py
```
Then visit http://localhost:8501 to use the web interface.

## Real-World Examples

### Better Email Marketing
```python
# Instead of: "Write a promotional email"
# You get: "Write a promotional email for returning customers announcing our spring sale. Include: personalized greeting, 3 highlighted products with benefits, clear discount information, and urgency element. Tone should be enthusiastic but not pushy. End with clear call-to-action button."
```

### Improved Content Creation
```python
# Instead of: "Create social media content"  
# You get: "Create an Instagram post for our eco-friendly water bottle launch. Include: attention-grabbing hook about sustainability, 3 key product benefits, lifestyle image suggestion, and relevant hashtags (#EcoFriendly #SustainableLiving #ZeroWaste). Keep text under 125 words."
```

### Professional Documentation
```python
# Instead of: "Write API documentation"
# You get: "Write user-friendly API documentation for the user authentication endpoint. Include: clear endpoint URL, required parameters with data types, example request/response, common error codes with solutions, and code samples in Python and JavaScript."
```

## How It Works

PromptCraft follows five time-tested principles that make prompts more effective:

### 1. Give Direction 🎯
Transform vague requests into specific instructions
- **Before**: "Write about dogs"
- **After**: "Write a 300-word guide for first-time dog owners covering feeding, training, and health basics"

### 2. Specify Format 📋
Get consistent, usable output every time
- **Before**: "List the benefits"
- **After**: "Create a numbered list of 5 benefits, each with a one-sentence explanation and real-world example"

### 3. Provide Examples 💡
Show the AI exactly what good looks like
- **Before**: "Write a product review"
- **After**: "Write a product review like this: 'I've used this for 3 months. The battery life is excellent (lasts 2 days), setup was simple (5 minutes), but the case scratches easily. Overall rating: 4/5 stars.'"

### 4. Evaluate Quality ✅
Set clear criteria for success
- **Before**: "Make it good"
- **After**: "Ensure the response is professional, includes specific examples, addresses common concerns, and has a clear call-to-action"

### 5. Divide and Conquer 🧩
Break complex tasks into simple steps
- **Before**: "Create a marketing campaign"
- **After**: "Step 1: Define target audience. Step 2: Identify their main problem. Step 3: Create 3 key messages. Step 4: Choose best channels for each message"

## What People Are Saying

*"PromptCraft turned our vague AI requests into precise instructions. Our content quality improved dramatically."* - Marketing Manager

*"I went from trial-and-error prompting to systematic prompt engineering. Game changer for our customer support automation."* - Operations Director

*"Finally, a tool that makes prompt engineering accessible without the technical jargon."* - Small Business Owner

## Who Uses PromptCraft

**Content Creators** - Generate more engaging blog posts, social media content, and marketing copy
**Developers** - Build better AI-powered features with reliable prompts
**Business Owners** - Automate customer communication and content creation
**Marketers** - Create consistent, effective campaigns across all channels
**Customer Support Teams** - Develop helpful, consistent response templates
**Anyone Working with AI** - Get better results with less trial and error

## Documentation

Our documentation is written by humans, for humans. No jargon, just practical guidance:

- **[Getting Started](docs/getting-started.md)** - New to PromptCraft? Start here
- **[User Guide](docs/user-guide.md)** - Complete feature overview
- **[Examples & Tutorials](docs/examples.md)** - Learn by doing with real scenarios
- **[Best Practices](docs/best-practices.md)** - Tips from experienced users
- **[Troubleshooting](docs/troubleshooting.md)** - Quick fixes for common issues
- **[Configuration](docs/configuration.md)** - Customize PromptCraft for your needs
- **[API Reference](docs/api-reference.md)** - Technical documentation

## Project Structure

```
PromptCraft/
├── promptcraft/          # Core library
├── examples/            # Real-world examples you can run
├── docs/               # Human-written documentation
├── scripts/            # Helper scripts
└── requirements.txt    # Dependencies
```

## Contributing

We welcome contributions from the community! Here's how you can help:

1. **Report Issues**: Found a bug? Let us know in the [GitHub issues](https://github.com/AIMLDev726/promptcraft/issues)
2. **Suggest Features**: Have an idea for improvement? We'd love to hear it
3. **Submit Code**: Fork the repo, make your changes, and submit a pull request
4. **Improve Documentation**: Help make our docs even more helpful
5. **Share Examples**: Add real-world examples that help others

For questions or support, reach out to us at: **aistudentlearn4@gmail.com**

## License

MIT License - Use PromptCraft freely in your personal and commercial projects. See the LICENSE file for full details.

## Credits

PromptCraft is built on the shoulders of giants:
- **LangChain** - For seamless AI provider integration
- **Streamlit** - For the beautiful web interface
- **The Prompt Engineering Community** - For sharing knowledge and best practices

---

**Ready to write better prompts?** [Get started now](docs/getting-started.md) or [try the examples](docs/examples.md)

*Built by humans who believe AI should be accessible to everyone.*

**Repository**: https://github.com/AIMLDev726/promptcraft  
**Contact**: aistudentlearn4@gmail.com
