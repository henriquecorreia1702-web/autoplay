# OpenAI API setup

This project can use prepaid OpenAI API credits through the Model Gateway. ChatGPT Go and API billing are separate products; the gateway uses API billing/credits.

## 1. Create a dedicated API key

1. Open the [OpenAI API keys page](https://platform.openai.com/api-keys).
2. Create a project-scoped key for Autoplay.
3. Store it only in your local environment as `OPENAI_API_KEY`.
4. Never paste the key into chat, commit it to Git, or put it in `models.toml`.

Example shell session (Linux/macOS):

```bash
export OPENAI_API_KEY="your-key"
```

For persistent local development, use a local `.env` file excluded by Git; do not upload it.

## 2. Configure the provider

Copy `config/models.example.toml` to `config/models.toml`. Set the exact model IDs available to your API project. Keep all roles disabled until the model IDs and pricing have been checked.

The current adapter sends requests to the OpenAI-compatible Chat Completions endpoint. Its base URL is `https://api.openai.com/v1`.

## 3. Cost discipline

- Start with one short test call and a small output-token limit.
- Configure the current input/output price per million tokens for the selected model in `models.toml`; do not rely on old copied prices.
- The gateway reports estimated cost from token usage and the configured rates. This is accounting telemetry, not a hard spending cap.
- Check API usage and project limits in the OpenAI Platform before running batches.
- Do not run the full character benchmark until a per-run budget guard has been implemented and tested.

Official references:
- [API quickstart](https://platform.openai.com/docs/quickstart)
- [API pricing](https://platform.openai.com/pricing)
- [API keys](https://platform.openai.com/api-keys)
