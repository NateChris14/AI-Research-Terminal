from datetime import UTC, datetime

import pytest

from terminal.domain.filing import Filing, InvalidFilingError
from terminal.repositories.in_memory import InMemoryFilingRepository
from terminal.services.save_filing import SaveFiling

def make_filing(company_symbol: str = "TCS", provider_filing_id: str = "F1") -> Filing:
    return Filing(
        provider="bse",
        provider_filing_id=provider_filing_id,
        company_symbol=company_symbol,
        category="results",
        title="Quaterly results",
        filed_at=datetime(2026, 10, 15, tzinfo=UTC),
    )

def test_saved_filing_can_be_fetched() -> None:
    repo = InMemoryFilingRepository()
    service = SaveFiling(repo)

    service.execute(make_filing())

    fetched = repo.get("bse", "F1")
    assert fetched is not None
    assert fetched.company_symbol == "TCS"

def test_saving_same_filing_twice_keeps_one_record() -> None:
    repo = InMemoryFilingRepository()
    service = SaveFiling(repo)

    first = service.execute(make_filing())
    second = service.execute(make_filing())

    assert first.created is True
    assert second.created is False
    assert repo.count() == 1

def test_filing_without_company_is_rejected() -> None:
    with pytest.raises(InvalidFilingError):
        make_filing(company_symbol="")

        