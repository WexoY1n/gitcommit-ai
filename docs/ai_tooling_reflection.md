# AI-Specific Tooling Reflection

The system integrates AI in two ways.

First, it uses an OpenAI-compatible LLM API as the main generation mechanism. The prompt instructs the model to return structured JSON with commit type, scope, summary, message, confidence, and rationale.

Second, it uses deterministic fallback rules when the API is not configured or returns invalid output. This fallback is not intended to replace the LLM, but it improves reproducibility and deployment stability.

Benefits:

- Faster commit message drafting.
- More consistent Conventional Commit format.
- API/fallback design prevents deployment failure caused by missing secrets.

Limitations:

- LLMs may misunderstand large refactoring diffs.
- A generated commit message still needs developer review.
- Some providers may use slightly different API URL conventions.

Mitigation:

- JSON-only prompt design.
- Regex validation of Conventional Commit format.
- Confidence and rationale included in the response.
- Environment-variable based API configuration.
