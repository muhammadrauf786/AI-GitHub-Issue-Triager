# Contributing

Thanks for your interest in the AI GitHub Issue Triager sketch.

## Setup

- Python 3.9+, pip install -r requirements.txt
- Your own GitHub token with issues and labels access only, and your own model key, in a local environment file, never committed
- Always dry-run first, test with fixture issues and stubbed replies, never apply to a live tracker while developing

## Pull requests

- Explain what changed and how it was tested
- Cover credential failure, reply validation, pull request exclusion and apply failure paths
- Keep honest limits explicit in the README
