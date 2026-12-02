.PHONY: check fmt up down

check:
    uv run ruff check .
	uv run ruff format --check .
	uv run mypy
	uv run pytest

fmt:
    uv run ruff check --fix .
	uv run ruff format .

up:
    docker compose up -d

down:
    docker compose down