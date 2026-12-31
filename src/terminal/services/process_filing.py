from terminal.domain.chunking import chunk_filing
from terminal.domain.filing import Filing
from terminal.services.ports import ChunkRepository, DocumentLoader


class ProcessFiling:
    def __init__(
        self, loader: DocumentLoader, chunks: ChunkRepository, max_chars: int
    ) -> None:
        self._loader = loader
        self._chunks = chunks
        self._max_chars = max_chars

    def execute(self, filing: Filing) -> int:
        pages = self._loader.load_pages(filing)
        chunks = chunk_filing(filing, pages, self._max_chars)
        self._chunks.replace_for_filing(filing.provider, filing.provider_filing_id, chunks)
        return len(chunks)