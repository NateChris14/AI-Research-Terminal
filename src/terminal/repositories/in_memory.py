from terminal.domain.filing import Filing


class InMemoryFilingRepository:
    def __init__(self) -> None:
        self._items: dict[tuple[str, str], Filing] = {}

    def get(self, provider: str, provider_filing_id: str) -> Filing | None:
        return self._items.get((provider, provider_filing_id))

    def add(self, filing: Filing) -> None:
        self._items[(filing.provider, filing.provider_filing_id)] = filing

    def count(self) -> int:
        return len(self._items)
