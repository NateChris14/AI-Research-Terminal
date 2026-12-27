from datetime import datetime

from terminal.domain.company import Company
from terminal.domain.filing import Filing


class InMemoryFilingProvider:
    def __init__(
            self,
            filings_by_symbol: dict[str, list[Filing]],
            error: Exception| None = None,
        ) -> None:

        self._filings_by_symbol = filings_by_symbol
        self._error = error

    def list_filings(self, company: Company, since: datetime) -> list[Filing]:
        if self._error is not None:
            raise self._error
        filings = self._filings_by_symbol.get(company.symbol, [])
        return [f for f in filings if f.filed_at >= since]
