# Deployment Strategy

The Flask app is configured for Render deployment.

- `requirements.txt` installs dependencies.
- `runtime.txt` fixes the Python runtime.
- `Procfile` starts the app with `gunicorn app:app`.
- `render.yaml` documents the web service configuration.
- API keys are configured as environment variables rather than committed to GitHub.

The CI/CD workflow runs tests automatically before deployment evidence is captured.
