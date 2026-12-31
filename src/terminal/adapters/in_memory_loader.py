from terminal.domain.filing import Filing
from terminal.services.ports import DocumentLoadError

class InMemoryDocumentLoader:
    def __init__(self,
                 pages_by_key: dict[tuple[str, str], lsit[str]],
                 error: Exception | None = None,
                ) -> None:

        self._pages_by_key = pages_by_key
        self._error = error

    def load_pages(self, filing: Filing) -> list[str]:
        if self._error is not None:
            raise self._error
        key = (filing.provider, filing.provider_filing_id)
        if key not in self._pages_by_key:
            raise DocumentLoadError(f"no document for {key}")
        return self._pages_by_key[key]