# Requirements Specification

## Business problem

Developers often write inconsistent or unclear Git commit messages. This project provides a meta-software development tool that analyses Git diffs and generates standardised Conventional Commit messages.

## Functional requirements

1. The system shall provide a Flask website for entering Git diff text.
2. The system shall provide a JSON API endpoint for commit message generation.
3. The system shall call an OpenAI-compatible LLM API when school API credentials are configured.
4. The system shall provide deterministic fallback generation when the API is unavailable.
5. The system shall validate the generated message against the Conventional Commits pattern.
6. The system shall display at least one automatically generated image on the website.
7. The system shall include generated SDLC documentation and UML diagrams.

## Non-functional requirements

- Reproducibility: the website must work without exposing API keys.
- Reliability: invalid input and excessive diff size must be handled safely.
- Maintainability: project files must be organised into source, tests, static assets, templates, docs, and CI configuration.
- Deployability: the generated Flask app must run locally and on a cloud platform through `gunicorn`.
