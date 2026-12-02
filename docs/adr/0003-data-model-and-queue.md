# 0003: Data model and job queue

- Status: Accepted
- Date: 2026-12-02

## Context

The system needs relational data (companies, filings, financials), vector
search over filing chunks, keyword search, and background jobs for ingestion.
It is built by one developer, so every extra component adds operating cost.
Free data sources are slow and unreliable, so ingestion must be retryable and
idempotent.

## Decision

- **Single store:** PostgreSQL with the pgvector extension holds relational
  data, chunk embeddings (HNSW index) and full-text search (`tsvector` with a
  GIN index). Hybrid retrieval combines both result lists with reciprocal rank
  fusion.
- **Job queue in Postgres:** background jobs live in a `jobs` table and are
  claimed with `FOR UPDATE SKIP LOCKED`. Jobs have leases, an attempt counter, a
  `run_after` time for backoff, and a unique `idempotency_key`. Jobs that exhaust
  their attempts move to a `dead` status for inspection.
- **Idempotent ingestion:** `filings` has a unique constraint on
  `(provider, provider_filing_id)`, so repeating an ingestion cannot create
  duplicates.
- **Redis deferred:** Redis is not part of v1. It is added at scaling stage 1
  for caching and rate limiting, when measured load or free-tier quotas justify it.
- **Embedding provenance:** each chunk stores the embedding model name, so
  re-embedding can be done deliberately. The vector dimension is fixed in the
  migration once the embedding model is chosen (before M2).

## Consequences

- One database to run, back up and test. Enqueuing a job and writing the data it
  refers to can happen in the same transaction.
- `SKIP LOCKED` suits modest job volume. Workers must renew leases, and a crashed
  worker's job becomes claimable again after its lease expires.
- Using `SKIP LOCKED` is limited to the jobs table. It gives an intentionally
  inconsistent view and must not be used for general queries.
- Vector search shares resources with relational workloads. This is fine at
  portfolio scale.
- Moving to a dedicated vector database or a broker later means writing a new
  adapter behind the existing port, not rewriting services. Likely triggers are
  a very large vector count, high query rates, strict latency targets or
  throughput that a Postgres queue cannot sustain.
- Rows with embeddings are large and re-embedding churns them, so schedule
  re-embedding deliberately.