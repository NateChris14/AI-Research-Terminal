# 0001: Modular monolith

## Context
One developer, a portfolio project, a need for clear layer separation.

## Decision
One FastAPI codebase with API, services, domain, repositories and adapters.
A worker runs from the same codebase. No microservices.

## Consequences
Simple deployment and fast refactoring. Split a service out only with a measured reason.