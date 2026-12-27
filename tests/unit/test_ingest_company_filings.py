from datetime import UTC, datetime

import pytest

from terminal.adapters.in_memory_provider import InMemoryFilingProvider
from terminal.domain.company import Company
from terminal.repositories.in_memory import InMemoryFilingRepository
from terminal.services.ingest_company_filings import IngestCompanyFilings
from terminal.services.ports import ProviderError
from terminal.services.save_filing import SaveFiling
from tests.unit.factories import make_filing

COMPANY = Company(market="IN", symbol="TCS", name="Tata Consultancy Services")
SINCE = datetime(2026, 1, 1, tzinfo=UTC)

def build(
        provider: InMemoryFilingProvider,
) -> tuple[InMemoryFilingRepository, IngestCompanyFilings]:

    repo = InMemoryFilingRepository()
    return IngestCompanyFilings(provider, SaveFiling(repo)), repo

def test_new_filings_are_saved_and_counted() -> None:

    provider = InMemoryFilingProvider(
        {"TCS": [make_filing(provider_filing_id="F1"), make_filing(provider_filing_id="F2")]}
    )

    service, repo = build(provider)

    summary = service.execute(COMPANY, SINCE)

    assert summary.created == 2
    assert summary.skipped == 0
    assert repo.count() == 2

def test_running_twice_is_idempotent() -> None:

    provider = InMemoryFilingProvider(
        {"TCS": [make_filing(provider_filing_id="F1"), make_filing(provider_filing_id="F2")]}

    )

    service, repo = build(provider)

    service.execute(COMPANY, SINCE)
    second = service.execute(COMPANY, SINCE)

    assert second.created == 0
    assert second.skipped == 2
    assert repo.count() == 2

def test_provider_failure_propagates_and_saves_nothing() -> None:

    provider = InMemoryFilingProvider({}, error=ProviderError("feed is down"))
    service, repo = build(provider)

    with pytest.raises(ProviderError):
        service.execute(COMPANY, SINCE)

    assert repo.count() == 0
