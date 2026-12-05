from dataclasses import dataclass
from datetime import datetime

class InvalidFilingError(ValueError):
    """Raised when a filing violates a domain role."""

@dataclass(frozen=True)
class Filing:
    """A filing is a record of a company's financial information for a specific period of time."""

    provider: str
    provider_filing_id: str
    company_symbol: str
    category: str
    title: str
    filed_at: datetime

    def __post_init__(self) -> None:
        if not self.company_symbol.strip():
            raise InvalidFilingError("company_symbol is required")
    