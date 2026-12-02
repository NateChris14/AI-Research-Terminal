# 0002: Staged authentication

- Status: Accepted
- Date: 2026-12-02

## Context

The terminal calls a paid LLM and will eventually hold per-user data such as
watchlists. A public demo with no protection is open to abuse and cost overruns.
Building full user accounts first would delay the core product (ingestion,
retrieval, answering and evals), which is what the project exists to show.

## Decision

Authentication is introduced in stages:

1. **v1 (milestones M0-M6):** a static API key, checked by a single FastAPI
   dependency, plus rate limiting. A separate admin key protects admin endpoints.
2. **v1.5:** email and password login with short-lived JWT access tokens and
   revocable refresh tokens stored in the database. Adds watchlists scoped to
   the logged-in user.
3. **Public launch only:** delegate identity to an external provider instead of
   running our own login system.

Auth lives in the API layer only. Routers resolve the caller through a
dependency and pass a plain `user_id` (or `None` in v1) to services. Services
and the domain never see tokens, passwords or HTTP objects.

## Consequences

- No auth code is written before M6, so M0-M5 stay focused on the core product.
- Swapping the auth mechanism does not touch business logic.
- Tests replace the auth dependency with an override and need no real tokens.
- `queries.user_id` is nullable from the start, so v1.5 needs no data rewrite.
- A shared API key identifies the application, not a person. It is acceptable
  for a portfolio demo but not for multi-user data.
- v1.5 must follow standard practice: hashed passwords, a fixed list of accepted
  JWT algorithms, expiry checks, rate-limited login and HTTPS.