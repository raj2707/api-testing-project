# API Testing Project

![API Tests](https://github.com/raj2707/api-testing-project/actions/workflows/api-tests.yml/badge.svg)

API test suite for JSONPlaceholder REST API using Python requests + pytest.

## Tech stack
- Python 3.12
- requests
- pytest + pytest-html
- GitHub Actions CI/CD

## Test scenarios
- GET all users / single user
- GET user not found (404)
- Validate required fields in response
- GET all posts / single post
- POST create new post
- PUT update post
- DELETE post
- Parametrized tests across multiple users and posts

## Project structure
tests/

├── test_users.py   — Users endpoint tests

└── test_posts.py   — Posts endpoint tests

conftest.py         — Session fixtures and base URL

pytest.ini          — pytest configuration
## How to run
pip install -r requirements.txt
pytest tests/ -v

## CI/CD
Tests run automatically on every push via GitHub Actions.
