from datetime import datetime
from typing import Protocol

from terminal.domain.company import Company
from terminal.domain.filing import Filing


class ProviderError(Exception):
    """Raised when a data provider fails or is unreachable."""

class FilingRepository(Protocol):
    def get(self, provider: str, provider_filing_id: str) -> Filing | None: ...

    def add(self, filing: Filing) -> None: ...

class FilingProvider(Protocol):
    def list_filings(self, company: Company, since: datetime) -> list[Filing]: ...

    