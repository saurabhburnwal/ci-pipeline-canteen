# Canteen Rush — CI Pipeline

A canteen ordering app backed by the Python standard library only (`http.server`).
This repo adds a GitHub Actions CI pipeline: **lint → test (Python 3.10/3.11/3.12 matrix) → build**,
with artifact uploads of test results and build output.

## Project layout

```
app.py              # the app (stdlib only)
static/index.html   # frontend
Dockerfile          # container image (python:3.12-alpine)
.dockerignore       # docker build context exclusions
requirements.txt    # pytest, pytest-cov, flake8
.flake8             # max-line-length = 120
.gitignore
tests/test_app.py   # unit tests for parse_menu / current_menu
.github/workflows/ci.yml
```

## Local development

```bash
# install dev dependencies
pip install -r requirements.txt

# lint
flake8 .

# test (with coverage and JUnit XML)
pytest --cov=. --cov-report=xml --junitxml=junit.xml

# build docker image
docker build -t canteen:ci .
```

## CI

Triggered on push to `main`, pull requests to `main`, and `workflow_dispatch`.
Jobs run in order: **lint** → **test** (3-version matrix) → **build**.
No deploy step. No secrets required.
