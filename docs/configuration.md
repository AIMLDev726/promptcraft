# Configuration Guide

This guide shows you how to set up and customize PromptCraft to work perfectly with your setup and preferences.

## Basic Configuration

### Quick Start Configuration

The easiest way to get started is to copy the example configuration and modify it:

```bash
# Copy the example config
copy .env.example .env
```

Then edit your `.env` file:
```bash
# Basic setup - just add your API key
OPENAI_API_KEY=your-openai-key-here

# Optional: Add other providers
ANTHROPIC_API_KEY=your-anthropic-key-here
GOOGLE_API_KEY=your-google-key-here
```

### Configuration File Structure

PromptCraft uses YAML configuration files for more advanced settings:

```yaml
# config.yaml - Main configuration file
providers:
  openai:
    api_key: "${OPENAI_API_KEY}"
    default_model: "gpt-3.5-turbo"
    max_tokens: 1000
    temperature: 0.7
  
  anthropic:
    api_key: "${ANTHROPIC_API_KEY}"
    default_model: "claude-3-haiku-20240307"
    max_tokens: 1000

enhancement:
  default_principles:
    - "Give Direction"
    - "Specify Format"
  
  quality_threshold: 7.0
  
ui:
  title: "My PromptCraft"
  default_provider: "openai"
  theme:
    primary_color: "#FF6B6B"
    background_color: "#FFFFFF"
```

## Provider-Specific Configuration

### OpenAI Configuration

```yaml
providers:
  openai:
    api_key: "${OPENAI_API_KEY}"
    organization: "${OPENAI_ORG_ID}"  # Optional
    default_model: "gpt-4"
    
    # Model-specific settings
    models:
      "gpt-3.5-turbo":
        max_tokens: 1000
        temperature: 0.7
        top_p: 1.0
      "gpt-4":
        max_tokens: 2000
        temperature: 0.5
        
    # Request settings
    timeout: 30
    max_retries: 3
    retry_delay: 1.0
```

**Available Models**:
- `gpt-3.5-turbo` - Fast and cost-effective
- `gpt-4` - Higher quality, more expensive
- `gpt-4-turbo` - Latest version with better performance

### Anthropic (Claude) Configuration

```yaml
providers:
  anthropic:
    api_key: "${ANTHROPIC_API_KEY}"
    default_model: "claude-3-haiku-20240307"
    
    models:
      "claude-3-haiku-20240307":
        max_tokens: 1000
        temperature: 0.7
      "claude-3-sonnet-20240229":
        max_tokens: 2000
        temperature: 0.5
      "claude-3-opus-20240229":
        max_tokens: 4000
        temperature: 0.3
        
    timeout: 45
    max_retries: 3
```

**Available Models**:
- `claude-3-haiku-20240307` - Fastest, most cost-effective
- `claude-3-sonnet-20240229` - Balanced performance and cost
- `claude-3-opus-20240229` - Highest intelligence

### Google (Gemini) Configuration

```yaml
providers:
  google:
    api_key: "${GOOGLE_API_KEY}"
    default_model: "gemini-pro"
    
    models:
      "gemini-pro":
        max_tokens: 2048
        temperature: 0.7
        top_p: 0.8
        top_k: 40
        
    timeout: 30
    max_retries: 3
```

### AWS Bedrock Configuration

```yaml
providers:
  bedrock:
    aws_access_key_id: "${AWS_ACCESS_KEY_ID}"
    aws_secret_access_key: "${AWS_SECRET_ACCESS_KEY}"
    region: "us-east-1"
    default_model: "anthropic.claude-v2"
    
    models:
      "anthropic.claude-v2":
        max_tokens: 1000
        temperature: 0.7
      "amazon.titan-text-express-v1":
        max_tokens: 2000
        temperature: 0.5
```

## Environment Variables

### Required Environment Variables

```bash
# At minimum, you need one AI provider
OPENAI_API_KEY=sk-your-openai-key

# Optional providers
ANTHROPIC_API_KEY=sk-ant-your-anthropic-key
GOOGLE_API_KEY=your-google-key
AWS_ACCESS_KEY_ID=your-aws-key
AWS_SECRET_ACCESS_KEY=your-aws-secret

# Optional organization settings
OPENAI_ORG_ID=org-your-org-id
```

### Advanced Environment Variables

```bash
# Performance settings
PROMPTCRAFT_TIMEOUT=30
PROMPTCRAFT_MAX_RETRIES=3
PROMPTCRAFT_BATCH_SIZE=10

# Debug settings
PROMPTCRAFT_DEBUG=false
PROMPTCRAFT_LOG_LEVEL=INFO

# Cache settings
PROMPTCRAFT_CACHE_DIR=~/.promptcraft/cache
PROMPTCRAFT_CACHE_TTL=3600
```

## Enhancement Configuration

### Custom Principles

You can define your own enhancement principles:

```yaml
enhancement:
  custom_principles:
    - name: "Add Personality"
      description: "Make the prompt more engaging and personable"
      template: "Add a conversational, friendly tone that matches our brand voice"
      
    - name: "Include Metrics"
      description: "Add specific, measurable outcomes"
      template: "Include specific numbers, percentages, or measurable goals"
      
    - name: "Address Objections"
      description: "Anticipate and address potential concerns"
      template: "Consider common objections and include responses to them"

  # Use your custom principles by default
  default_principles:
    - "Give Direction"
    - "Add Personality"
    - "Include Metrics"
```

### Quality Thresholds

Set minimum quality standards:

```yaml
enhancement:
  quality_settings:
    minimum_score: 7.0
    auto_retry_below: 6.0
    max_retry_attempts: 3
    
  scoring_weights:
    clarity: 0.3
    specificity: 0.25
    actionability: 0.25
    completeness: 0.2
```

## Web UI Configuration

### Basic UI Settings

```yaml
ui:
  title: "My Company PromptCraft"
  subtitle: "AI Prompt Enhancement Tool"
  
  # Default selections
  default_provider: "openai"
  default_model: "gpt-3.5-turbo"
  default_principles:
    - "Give Direction"
    - "Specify Format"
    
  # Layout options
  sidebar_expanded: true
  show_advanced_options: false
```

### Theme Customization

```yaml
ui:
  theme:
    # Colors (hex codes)
    primary_color: "#FF6B6B"
    background_color: "#FFFFFF"
    secondary_background_color: "#F0F2F6"
    text_color: "#262730"
    
    # Fonts
    font_family: "sans serif"
    
    # Layout
    wide_mode: true
    padding_top: 1
    padding_right: 1
    padding_left: 1
    padding_bottom: 1
```

### Feature Toggles

```yaml
ui:
  features:
    enable_comparison: true
    enable_batch_processing: true
    enable_export: true
    enable_history: true
    enable_templates: true
    
    # Advanced features
    show_quality_scores: true
    show_enhancement_reasoning: true
    show_token_usage: false
    show_cost_estimates: false
```

## Advanced Configuration

### Caching Configuration

```yaml
caching:
  enabled: true
  backend: "file"  # Options: file, redis, memory
  
  # File cache settings
  file_cache:
    directory: "~/.promptcraft/cache"
    max_size_mb: 100
    ttl_seconds: 3600
    
  # Redis cache settings (if using Redis)
  redis_cache:
    host: "localhost"
    port: 6379
    db: 0
    password: null
    ttl_seconds: 3600
```

### Logging Configuration

```yaml
logging:
  level: "INFO"  # DEBUG, INFO, WARNING, ERROR
  format: "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
  
  # File logging
  file:
    enabled: true
    path: "logs/promptcraft.log"
    max_size_mb: 10
    backup_count: 5
    
  # Console logging
  console:
    enabled: true
    colored: true
```

### Performance Tuning

```yaml
performance:
  # Request settings
  timeout: 30
  max_retries: 3
  retry_delay: 1.0
  
  # Concurrency
  max_concurrent_requests: 5
  batch_size: 10
  
  # Rate limiting
  requests_per_minute: 60
  requests_per_hour: 1000
```

## Configuration for Different Environments

### Development Configuration

```yaml
# config-dev.yaml
providers:
  openai:
    default_model: "gpt-3.5-turbo"  # Cheaper for testing

enhancement:
  quality_threshold: 6.0  # Lower threshold for faster iteration

logging:
  level: "DEBUG"
  
performance:
  timeout: 60  # Longer timeout for debugging
```

### Production Configuration

```yaml
# config-prod.yaml
providers:
  openai:
    default_model: "gpt-4"  # Higher quality for production

enhancement:
  quality_threshold: 8.0  # Higher standards

logging:
  level: "WARNING"
  file:
    enabled: true
    
performance:
  timeout: 30
  max_retries: 5
  
caching:
  enabled: true
  ttl_seconds: 7200  # Longer cache for production
```

### Team Configuration

```yaml
# config-team.yaml
ui:
  title: "Marketing Team PromptCraft"
  
enhancement:
  default_principles:
    - "Give Direction"
    - "Specify Format"
    - "Provide Examples"  # Examples important for consistency
    
  custom_principles:
    - name: "Brand Voice"
      description: "Ensure content matches our brand voice"
      template: "Write in our established brand voice: professional yet approachable"
```

## Loading Configuration

### From File

```python
from promptcraft import Config

# Load specific config file
config = Config.from_file("config.yaml")

# Load environment-specific config
config = Config.from_file(f"config-{os.getenv('ENVIRONMENT', 'dev')}.yaml")
```

### Programmatic Configuration

```python
from promptcraft import Config

# Create config in code
config = Config({
    "providers": {
        "openai": {
            "api_key": os.getenv("OPENAI_API_KEY"),
            "default_model": "gpt-3.5-turbo"
        }
    },
    "enhancement": {
        "default_principles": ["Give Direction", "Specify Format"]
    }
})

# Use the config
enhancer = PromptEnhancer(config=config)
```

### Environment-Based Configuration

```python
import os
from promptcraft import Config

# Different config based on environment
env = os.getenv("ENVIRONMENT", "development")

if env == "production":
    config = Config.from_file("config-prod.yaml")
elif env == "testing":
    config = Config.from_file("config-test.yaml")
else:
    config = Config.from_file("config-dev.yaml")
```

## Configuration Validation

### Validate Your Configuration

```python
from promptcraft import Config

try:
    config = Config.from_file("config.yaml")
    config.validate()
    print("✅ Configuration is valid!")
except ConfigError as e:
    print(f"❌ Configuration error: {e}")
```

### Check API Keys

```python
async def test_configuration():
    config = Config.from_file("config.yaml")
    
    for provider_name, provider_config in config.providers.items():
        try:
            enhancer = PromptEnhancer(provider=provider_name, config=config)
            result = await enhancer.enhance_prompt("test")
            print(f"✅ {provider_name} working correctly")
        except Exception as e:
            print(f"❌ {provider_name} error: {e}")

asyncio.run(test_configuration())
```

## Troubleshooting Configuration

### Common Issues

**Configuration file not found**:
```python
# Check if file exists
import os
print(os.path.exists("config.yaml"))  # Should be True

# Use absolute path if needed
config = Config.from_file("/full/path/to/config.yaml")
```

**Environment variables not loaded**:
```python
# Check environment variables
import os
print(os.getenv("OPENAI_API_KEY"))  # Should show your key

# Load .env file manually if needed
from dotenv import load_dotenv
load_dotenv()
```

**YAML syntax errors**:
```python
# Test YAML parsing
import yaml
with open("config.yaml", "r") as file:
    try:
        data = yaml.safe_load(file)
        print("YAML is valid")
    except yaml.YAMLError as e:
        print(f"YAML error: {e}")
```

---

*Need help with a specific configuration scenario? Check our [Troubleshooting Guide](troubleshooting.md) or [Examples](examples.md) for more guidance.*
