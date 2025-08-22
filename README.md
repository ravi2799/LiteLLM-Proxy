# LiteLLM Proxy Setup Guide

This guide explains how to add new models and build Docker containers for the LiteLLM proxy.

## Project Structure

```
├── litellm_config.yaml    # Main configuration file
├── .env                   # Environment variables
├── Dockerfile.build_from_pip  # Docker build file
├── requirements.txt       # Python dependencies
└── docker command.txt     # Docker build/run commands
```

## Adding New Models

### 1. Update Configuration File

Edit `litellm_config.yaml` to add your new model. The configuration follows this pattern:

```yaml
model_list:
  - model_name: your-model-name
    litellm_params:
      model: provider/model-identifier
      api_key: os.environ/YOUR_API_KEY
      api_base: os.environ/YOUR_API_BASE  # Optional, for custom endpoints
```

### 2. Supported Providers

#### OpenAI Models
```yaml
- model_name: gpt-4o
  litellm_params:
    model: openai/gpt-4o
    api_key: os.environ/OPENAI_API_KEY
```

#### Google Gemini Models
```yaml
- model_name: gemini-2.0-flash
  litellm_params:
    model: gemini/gemini-2.0-flash
    api_key: os.environ/GOOGLE_API_KEY
```

#### Databricks Models
```yaml
- model_name: llama-4-maverick
  litellm_params:
    model: databricks/llama-4-maverick
    api_key: os.environ/DATABRICKS_API_KEY
    api_base: os.environ/DATABRICKS_API_BASE
```

**Important for Databricks**: The `api_base` should be the base serving endpoint URL without the model name or `/invocations` suffix. LiteLLM automatically appends these.

Example:
- ✅ Correct: `https://dbc-f54f5688-178a.cloud.databricks.com/serving-endpoints`
- ❌ Incorrect: `https://dbc-f54f5688-178a.cloud.databricks.com/serving-endpoints/llama-4-maverick/invocations`

### 3. Set Environment Variables

Add your API credentials to the `.env` file:

```bash
# OpenAI
OPENAI_API_KEY="your-openai-api-key"

# Google
GOOGLE_API_KEY="your-google-api-key"

# Databricks
DATABRICKS_API_KEY="your-databricks-token"
DATABRICKS_API_BASE="https://your-workspace.cloud.databricks.com/serving-endpoints"
```

### 4. Update Master Key

Change the default master key in `litellm_config.yaml`:

```yaml
general_settings:
  master_key: your-secure-key  # Change from default sk-1234
```

## Docker Setup

### Building the Docker Image

Use the provided Dockerfile to build your image:

```bash
docker build \
  -f Dockerfile.build_from_pip \
  -t litellm-proxy \
  .
```

### Running the Container

Run the container with your configuration and environment variables:

```bash
docker run \
  -v $(pwd)/litellm_config.yaml:/app/config.yaml \
  -e OPENAI_API_KEY="your-openai-key" \
  -e GOOGLE_API_KEY="your-google-key" \
  -e DATABRICKS_API_KEY="your-databricks-token" \
  -e DATABRICKS_API_BASE="your-databricks-base-url" \
  -p 4000:4000 \
  litellm-proxy \
  --config /app/config.yaml --detailed_debug
```

### Docker Image Details

The Docker image is built on `cgr.dev/chainguard/python:latest-dev` and includes:
- LiteLLM proxy with version 1.57.3
- Prometheus client for metrics
- Langfuse for observability
- Prisma for database operations

### Port Configuration

The proxy runs on port 4000 by default. Access it at `http://localhost:4000`.

## Testing Your Setup

1. **Health Check**: Visit `http://localhost:4000/health`
2. **Model List**: Visit `http://localhost:4000/v1/models`
3. **Test API Call**:
   ```bash
   curl -X POST http://localhost:4000/v1/chat/completions \
     -H "Authorization: Bearer your-master-key" \
     -H "Content-Type: application/json" \
     -d '{
       "model": "your-model-name",
       "messages": [{"role": "user", "content": "Hello!"}]
     }'
   ```

## Troubleshooting

### Common Issues

1. **Model not found**: Verify the model name in `litellm_config.yaml` matches your API call
2. **Authentication errors**: Check your API keys in the `.env` file
3. **Databricks connection issues**: Ensure `DATABRICKS_API_BASE` doesn't include model-specific paths

### Debug Mode

Run with `--detailed_debug` flag for verbose logging:

```bash
docker run ... litellm-proxy --config /app/config.yaml --detailed_debug
```

### Logs

Check container logs for detailed error information:

```bash
docker logs <container-id>
```

## Security Best Practices

1. **Never commit API keys** to version control
2. **Use strong master keys** for authentication
3. **Regularly rotate API credentials**
4. **Use environment variables** for sensitive configuration
5. **Run containers with minimal privileges**

## Additional Resources

- [LiteLLM Documentation](https://docs.litellm.ai/)
- [Supported Models](https://docs.litellm.ai/docs/providers)
- [Configuration Reference](https://docs.litellm.ai/docs/proxy/configs)
