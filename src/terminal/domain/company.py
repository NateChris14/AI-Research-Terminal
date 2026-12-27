from dataclasses import dataclass


class InvalidCompanyError(ValueError):
    """Raised when a company violates a domain rule."""


@dataclass(frozen=True)
class Company:
    market: str
    symbol: str
    name: str

    def __post_init__(self) -> None:
        if not self.market.strip():
            raise InvalidCompanyError("market is required")
        if not self.symbol.strip():
            raise InvalidCompanyError("symbol is required")
