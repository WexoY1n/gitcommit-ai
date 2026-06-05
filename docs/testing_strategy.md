# Testing Strategy

The project uses pytest and GitHub Actions.

## Tested areas

- Health endpoint returns service status and generation mode.
- Commit API returns a Conventional Commit message.
- Empty input uses a safe fallback.
- Invalid payload returns an error response.
- Very large diff input is rejected.
- Valid LLM output is accepted.
- Invalid LLM output triggers deterministic fallback.

This testing strategy supports both deployment reliability and responsible AI integration.
