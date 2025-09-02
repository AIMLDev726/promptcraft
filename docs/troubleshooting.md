# Troubleshooting Guide

Having issues with PromptCraft? This guide covers the most common problems and their solutions. Most issues can be resolved in just a few minutes.

## Installation Problems

### "pip install failed" or "Package not found"

**Problem**: Installation command doesn't work
**Quick Fix**:
```bash
# Try upgrading pip first
python -m pip install --upgrade pip

# Then install requirements
pip install -r requirements.txt

# If that fails, try installing individually
pip install streamlit
pip install langchain
pip install openai
```

**If you're still stuck**:
- Check your Python version: `python --version` (need 3.8+)
- Try using `python3` instead of `python`
- On Windows, try `py` instead of `python`

### "Permission denied" errors

**Problem**: Can't install packages due to permissions
**Quick Fix**:
```bash
# Use user installation
pip install --user -r requirements.txt

# Or create a virtual environment (recommended)
python -m venv promptcraft_env
source promptcraft_env/bin/activate  # On Windows: promptcraft_env\Scripts\activate
pip install -r requirements.txt
```

## API Key Issues

### "Authentication failed" or "Invalid API key"

**Problem**: Your AI provider isn't accepting your API key
**Step-by-step fix**:

1. **Check your API key format**:
   ```bash
   # OpenAI keys start with 'sk-'
   # Anthropic keys start with 'sk-ant-'
   # Make sure there are no extra spaces
   ```

2. **Verify your .env file**:
   ```
   # File should be named exactly ".env" (with the dot)
   OPENAI_API_KEY=sk-your-key-here
   # No quotes, no spaces around the =
   ```

3. **Test your key separately**:
   ```python
   import openai
   openai.api_key = "your-key-here"
   
   # Try a simple request
   response = openai.chat.completions.create(
       model="gpt-3.5-turbo",
       messages=[{"role": "user", "content": "Hello"}]
   )
   print(response)
   ```

4. **Check your account**:
   - Do you have credits remaining?
   - Is your account in good standing?
   - Are you using the correct API key (not a different type of key)?

### "Rate limit exceeded"

**Problem**: Too many requests to the AI service
**Quick Fix**:
```python
# Add delays between requests
import asyncio

async def with_retry(func, max_retries=3):
    for attempt in range(max_retries):
        try:
            return await func()
        except RateLimitError:
            if attempt < max_retries - 1:
                await asyncio.sleep(2 ** attempt)  # Exponential backoff
            else:
                raise

# Use it like this:
result = await with_retry(lambda: enhancer.enhance_prompt("your prompt"))
```

## Code Errors

### "asyncio" or "await" errors

**Problem**: Getting errors about async functions
**Common causes and fixes**:

**Error**: `SyntaxError: 'await' outside function`
**Fix**: Make sure you're using `await` inside an `async` function:
```python
# Wrong
result = await enhancer.enhance_prompt("test")

# Right
async def main():
    result = await enhancer.enhance_prompt("test")

asyncio.run(main())
```

**Error**: `RuntimeError: asyncio.run() cannot be called from a running event loop`
**Fix**: You're already in an async environment (like Jupyter):
```python
# In Jupyter notebooks, use this instead of asyncio.run()
result = await enhancer.enhance_prompt("test")
```

### Import errors

**Problem**: `ModuleNotFoundError` or `ImportError`
**Quick Fix**:
```python
# Check what's installed
pip list | grep promptcraft  # On Windows: pip list | findstr promptcraft

# Make sure you're in the right directory
import sys
print(sys.path)

# Add the PromptCraft directory if needed
sys.path.append('/path/to/promptcraft')
```

### Configuration errors

**Problem**: `ConfigError` or configuration not loading
**Step-by-step fix**:

1. **Check your config file exists**:
   ```python
   import os
   print(os.path.exists("config.yaml"))  # Should be True
   ```

2. **Validate YAML syntax**:
   ```python
   import yaml
   with open("config.yaml", "r") as file:
       config = yaml.safe_load(file)
       print(config)  # Should print your config, not an error
   ```

3. **Use the default config**:
   ```python
   from promptcraft import Config
   
   # Create a minimal working config
   config = Config({
       "providers": {
           "openai": {
               "api_key": "your-key-here",
               "default_model": "gpt-3.5-turbo"
           }
       }
   })
   ```

## Performance Issues

### "Responses are too slow"

**Problem**: PromptCraft is taking too long to respond
**Solutions by cause**:

**Using expensive models**:
```python
# Switch to faster models for testing
enhancer = PromptEnhancer(provider="openai", model="gpt-3.5-turbo")  # Faster
# Instead of: model="gpt-4"  # Slower but higher quality
```

**Processing too many prompts**:
```python
# Use batch processing instead of individual calls
prompts = ["prompt1", "prompt2", "prompt3"]
results = await enhancer.enhance_batch(prompts)  # Much faster
```

**Network issues**:
```python
# Add timeouts and retries
from httpx import Timeout

enhancer = PromptEnhancer(
    provider="openai",
    timeout=Timeout(30.0)  # 30 second timeout
)
```

### "Out of memory" errors

**Problem**: System running out of memory
**Quick fixes**:
```python
# Process in smaller batches
large_prompt_list = [...]  # Your big list
batch_size = 10

for i in range(0, len(large_prompt_list), batch_size):
    batch = large_prompt_list[i:i+batch_size]
    results = await enhancer.enhance_batch(batch)
    # Process results immediately, don't store everything
```

## Web UI Problems

### Streamlit won't start

**Problem**: `python run_ui.py` doesn't work
**Step-by-step fix**:

1. **Check if Streamlit is installed**:
   ```bash
   streamlit --version
   ```

2. **Try running directly**:
   ```bash
   streamlit run promptcraft/ui.py
   ```

3. **Check for port conflicts**:
   ```bash
   # Try a different port
   streamlit run promptcraft/ui.py --server.port 8502
   ```

4. **Look for error messages**:
   ```bash
   # Run with debug info
   streamlit run promptcraft/ui.py --logger.level debug
   ```

### Web interface shows errors

**Problem**: UI loads but shows error messages
**Common fixes**:

**API key errors**: Check the "API Key Issues" section above

**Model not available**: 
```python
# In the UI, try switching to a different model
# Or check if your account has access to the selected model
```

**Configuration errors**:
```python
# Reset to default settings in the UI
# Or delete and recreate your config file
```

## Quality Issues

### "Enhanced prompts don't seem better"

**Problem**: PromptCraft's suggestions aren't helpful
**Debugging steps**:

1. **Check your input**:
   ```python
   # Make sure your original prompt has room for improvement
   original = "Write something"  # Very vague - good candidate for enhancement
   # vs
   original = "Write a professional email to John Smith..."  # Already specific
   ```

2. **Try different principles**:
   ```python
   # Test different combinations
   result1 = await enhancer.enhance_prompt(prompt, principles=["Give Direction"])
   result2 = await enhancer.enhance_prompt(prompt, principles=["Specify Format"])
   result3 = await enhancer.enhance_prompt(prompt, principles=["Provide Examples"])
   ```

3. **Use the comparer**:
   ```python
   from promptcraft import PromptComparer
   
   comparer = PromptComparer(provider="openai")
   results = await comparer.compare_prompts([
       "Your original prompt",
       "Enhanced version 1",
       "Enhanced version 2"
   ])
   
   # Look at the quality scores
   for result in results:
       print(f"Score: {result.quality_score}, Prompt: {result.prompt}")
   ```

### "Results are inconsistent"

**Problem**: Same prompt gives different results each time
**Solutions**:

```python
# Set temperature to 0 for consistent results
enhancer = PromptEnhancer(
    provider="openai",
    model="gpt-3.5-turbo",
    temperature=0.0  # Most consistent
)

# Test multiple times and average
results = []
for i in range(5):
    result = await enhancer.enhance_prompt("your prompt")
    results.append(result)

# Pick the most common enhancement approach
```

## Getting More Help

### Enable Debug Mode

```python
import logging
logging.basicConfig(level=logging.DEBUG)

# Now PromptCraft will show detailed debug information
```

### Check System Information

```python
import sys
import platform

print(f"Python version: {sys.version}")
print(f"Platform: {platform.platform()}")
print(f"PromptCraft location: {promptcraft.__file__}")

# Check installed packages
import pkg_resources
packages = [pkg.key for pkg in pkg_resources.working_set]
print(f"Installed packages: {sorted(packages)}")
```

### Test Basic Functionality

```python
# Minimal test to verify everything works
import asyncio
from promptcraft import PromptEnhancer

async def basic_test():
    try:
        enhancer = PromptEnhancer(provider="openai", model="gpt-3.5-turbo")
        result = await enhancer.enhance_prompt("Write a test message")
        print("✅ Basic functionality works!")
        print(f"Original: Write a test message")
        print(f"Enhanced: {result.enhanced_prompt}")
    except Exception as e:
        print(f"❌ Error: {e}")
        print("Check your API key and internet connection")

asyncio.run(basic_test())
```

## Still Stuck?

If none of these solutions work:

1. **Check the GitHub Issues**: Someone might have already reported and solved your problem
2. **Create a Minimal Example**: Strip your code down to the smallest possible version that shows the problem
3. **Include System Info**: Python version, operating system, PromptCraft version
4. **Share Error Messages**: Include the complete error message, not just "it doesn't work"

### Common Environment Issues

**Windows users**:
- Use PowerShell or Command Prompt, not Git Bash for installation
- Some antivirus software blocks Python package installation

**Mac users**:
- You might need to install Xcode command line tools: `xcode-select --install`
- Use `python3` instead of `python`

**Linux users**:
- You might need to install Python development headers: `sudo apt-get install python3-dev`
- Check that you have the latest pip: `python3 -m pip install --upgrade pip`

---

*Remember: Most issues are quick fixes! Don't give up - PromptCraft is designed to be reliable and user-friendly.*
