# Python CI/CD with GitHub Actions and Docker

A small Python project demonstrating automated testing, Docker image building,
and publishing to Docker Hub.

## Project contents

- `app.py` - simple Python application
- `test_app.py` - automated test using pytest
- `requirements.txt` - Python test dependency
- `Dockerfile` - instructions to package the application
- `.github/workflows/ci-cd.yml` - GitHub Actions pipeline

## Run locally

Requirements: Python 3.11+ and Docker (Docker is only needed for the container steps).

```bash
python -m pip install -r requirements.txt
python app.py
python -m pytest -v
```

Expected application output:

```text
Hello! Welcome to CI/CD using Docker and GitHub.
```

Expected test result: `1 passed`.

## Build and run with Docker

From the project root:

```bash
docker build -t python-ci-cd .
docker run --rm python-ci-cd
```

## Upload to GitHub

1. Create a new, empty GitHub repository named `python-ci-cd`.
2. Open a terminal in this project folder.
3. Run the following commands, replacing the repository URL:

```bash
git init
git add .
git commit -m "Initial Python CI/CD project"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/python-ci-cd.git
git push -u origin main
```

## Enable Docker Hub publishing

The workflow runs tests and builds a Docker image on pull requests. When code is
pushed to `main`, it runs the tests, builds the image, and publishes it to Docker Hub.

1. Create a Docker Hub account and create an access token in your account's
   security settings.
2. In your GitHub repository, open **Settings → Secrets and variables → Actions**.
3. Add these repository secrets:
   - `DOCKERHUB_USERNAME`: your Docker Hub username
   - `DOCKERHUB_TOKEN`: the Docker Hub access token (not your account password)
4. Push a commit to the `main` branch, or rerun the workflow.

The published image will be available as:

```text
YOUR-DOCKERHUB-USERNAME/python-ci-cd:latest
```

A second tag containing the Git commit SHA is also published.

Pull and run the published image:

```bash
docker pull YOUR-DOCKERHUB-USERNAME/python-ci-cd:latest
docker run --rm YOUR-DOCKERHUB-USERNAME/python-ci-cd:latest
```

## What the pipeline does

1. A push or pull request targeting `main` triggers GitHub Actions.
2. The `test` job checks out the code, installs dependencies, and runs pytest.
3. The `docker` job starts only if tests pass.
4. For pull requests, Docker builds the image without publishing it.
5. For pushes to `main`, GitHub Actions logs in to Docker Hub and publishes
   `latest` and commit-SHA image tags.

## Important

This project demonstrates CI plus automated Docker image publishing (continuous
delivery). It does not deploy to a remote production server. A deployment job
would need a target server or hosting platform and its deployment credentials.
