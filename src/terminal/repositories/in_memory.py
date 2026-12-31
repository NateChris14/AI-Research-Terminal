from terminal.domain.chunking import Chunk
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


class InMemoryChunkRepository:
    def __init__(self) -> None:
        self._items: dict[tuple[str, str], list[Chunk]] = {}

    def replace_for_filing(
        self, provider: str, provider_filing_id: str, chunks: list[Chunk]
    ) -> None:
        self._items[(provider, provider_filing_id)] = list(chunks)

    def list_for_filing(self, provider: str, provider_filing_id: str) -> list[Chunk]:
        return list(self._items.get((provider, provider_filing_id), []))
