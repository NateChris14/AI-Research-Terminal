# Research Terminal

An AI research assistant for Indian listed companies. It ingests exchange
filings, retrieves relevant passages with hybrid search, and answers questions
with citations to the source document and page. When the evidence is missing,
it says "I don't know" instead of guessing. Built as a portfolio project to
demonstrate production-style Python backend practices: test-driven development,
layered architecture, evals and observability. US market support is planned
for later.

## Disclaimer

This project is for education and demonstration only. It is **not investment
advice**. Outputs may be incomplete or wrong, and data may be delayed or
inaccurate. Do not make financial decisions based on it.

## Quick start

Requirements: [uv](https://docs.astral.sh/uv/), Docker and Make.

```bash
cp .env.example .env     # local settings; never commit .env
uv sync                  # install dependencies
make up                  # start Postgres with pgvector
make check               # lint, format check, type check, tests
```

Stop the database with `make down`.

## Project layout

```text
src/terminal/
  api/            HTTP routers and schemas
  services/       use cases
  domain/         entities and rules, no I/O
  repositories/   storage interfaces and implementations
  adapters/       data providers, LLM, parser
  workers/        background jobs
tests/            unit, integration, contract, evals
docs/adr/         architecture decision records
```

## Architecture decisions

Key design choices are recorded in [docs/adr](docs/adr).

## Status

Milestone M0 (project skeleton) in progress. See the ADRs for the roadmap decisions.