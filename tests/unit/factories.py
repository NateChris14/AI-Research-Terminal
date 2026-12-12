from datetime import UTC, datetime

from terminal.domain.filing import Filing


def make_filing(company_symbol: str = "TCS", provider_filing_id: str = "F1") -> Filing:
    return Filing(
        provider="bse",
        provider_filing_id=provider_filing_id,
        company_symbol=company_symbol,
        category="results",
        title="Quarterly results",
        filed_at=datetime(2026, 10, 15, tzinfo=UTC),
    )
