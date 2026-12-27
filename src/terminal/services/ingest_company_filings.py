from dataclasses import dataclass
from datetime import datetime

from terminal.domain.company import Company
from terminal.services.ports import FilingProvider
from terminal.services.save_filing import SaveFiling


@dataclass(frozen=True)
class IngestSummary:
    created: int
    skipped: int


class IngestCompanyFilings:
    def __init__(self, provider: FilingProvider, save_filing: SaveFiling) -> None:
        self._provider = provider
        self._save_filing = save_filing

    def execute(self, company: Company, since: datetime) -> IngestSummary:
        created = 0
        skipped = 0
        for filing in self._provider.list_filings(company, since):
            if self._save_filing.execute(filing).created:
                created += 1
            else:
                skipped += 1
        return IngestSummary(created=created, skipped=skipped)
