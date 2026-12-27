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

## Status

Early development. Implemented so far:

- Filing domain model with validation.
- Idempotent filing persistence via `SaveFiling`, keyed on
  `(provider, provider_filing_id)`, with an in-memory repository for tests.
- Page-aware filing chunking via `chunk_filing`, respecting a maximum chunk
  size and preserving source page numbers.

In progress:

- Company domain model.
- Company ingestion service: fetching filings from a provider and saving only
  new ones.

Not yet built:

- PostgreSQL repository, embeddings and hybrid retrieval.
- HTTP API, LLM answering and evals.

See the [ADRs](docs/adr) for the roadmap and design decisions.

## Quick start

Requirements: [uv](https://docs.astral.sh/uv/), Docker and Make.

```bash
cp .env.example .env     # local settings; never commit .env
uv sync                  # install dependencies
make up                  # start Postgres with pgvector
make check               # lint, format check, type check, tests
```

Stop the database with `make down`. Run `make fmt` to auto-fix lint and
formatting.

### Environment variables

| Variable       | Purpose                                   | Default example                                              |
| -------------- | ----------------------------------------- | ------------------------------------------------------------ |
| `DATABASE_URL` | Postgres connection string                | `postgresql://terminal:terminal@localhost:5432/terminal`     |
| `API_KEY`      | Static API key for the future HTTP API    | `change-me`                                                  |
| `LLM_PROVIDER` | LLM backend to use (`fake` for local/dev) | `fake`                                                       |

## Development

- `make check` runs Ruff lint, Ruff format check, mypy (strict) and pytest.
- Unit tests live in `tests/unit` and need no external services.
- Tests marked `integration` require a running Postgres (`make up`).
- CI runs the same checks on every push and pull request.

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

Key design choices are recorded in [docs/adr](docs/adr):

- [0001: Modular monolith](docs/adr/0001-modular-monolith.md)
- [0002: Staged authentication](docs/adr/0002-staged-authentication.md)
- [0003: Data model and job queue](docs/adr/0003-data-model-and-queue.md)
