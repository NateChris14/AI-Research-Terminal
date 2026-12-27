from dataclasses import dataclass

from terminal.domain.filing import Filing
from terminal.services.ports import FilingRepository


@dataclass(frozen=True)
class SaveResult:
    created: bool
    filing: Filing


class SaveFiling:
    def __init__(self, repo: FilingRepository) -> None:
        self._repo = repo

    def execute(self, filing: Filing) -> SaveResult:
        existing = self._repo.get(filing.provider, filing.provider_filing_id)
        if existing is not None:
            return SaveResult(created=False, filing=existing)
        self._repo.add(filing)
        return SaveResult(created=True, filing=filing)
