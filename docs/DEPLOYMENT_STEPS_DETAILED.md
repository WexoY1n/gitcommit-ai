# Detailed Deployment Steps

1. Open a terminal in `Task2/generated_app`.
2. Run `pytest -q` and confirm all tests pass.
3. Create a GitHub repository and push this folder as the repository root.
4. Open the GitHub `Actions` tab and wait for the workflow to turn green.
5. Create a Render Web Service from the repository.
6. Use build command `pip install -r requirements.txt`.
7. Use start command `gunicorn app:app`.
8. Add environment variables for the school API.
9. Open the Render URL and test the website.
10. Capture three screenshots: commit records, website deployment, and CI/CD workflow.
