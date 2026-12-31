import pytest

from terminal.adapters.in_memory_provider import InMemoryDocumentLoader
from terminal.repositories.in_memory import InMemoryChunkRepository
from terminal.services.ports import DocumentLoadError
from terminal.services.process_filing import ProcessFiling
from tests.unit.factories import make_filing

FILING = make_filing()
KEY = ("bse", "F1")
PAGES = ["alpha beta gamma delta", "epsilon zeta"]

def test_chunks_are_stored_with_page_numbers() -> None:
    repo = InMemoryChunkRepository()
    service = ProcessFiling(InMemoryDocumentLoader({KEY: PAGES}), repo, max_chars=20)

    count = service.execute(FILING)

    stored = repo.list_for_filing("bse", "F1")
    assert count == len(stored)
    assert count > 0
    assert {c.page for c in stored} == {1, 2}

def test_reprocessing_replaces_instead_of_duplicating() -> None:
    repo = InMemoryChunkRepository()
    service = ProcessFiling(InMemoryDocumentLoader({KEY: PAGES}), repo, max_chars=20)

    first = service.execute(FILING)
    second = service.execute(FILING)

    assert first == second
    assert len(repo.list_for_filing("bse", "F1")) == first

def test_load_failure_propagates_and_keeps_existing_chunks() -> None:
    repo = InMemoryChunkRepository()
    ProcessFiling(InMemoryDocumentLoader({KEY: PAGES}), repo, max_chars=20).execute(FILING)
    before = repo.list_for_filing("bse", "F1")
    failing = ProcessFiling(
        InMemoryDocumentLoader({}, error=DocumentLoadError("pdf unreadable")),
        repo,
        max_chars=20
    )

    with pytest.raises(DocumentLoadError):
        failing.execute(FILING)

    assert repo.list_for_filing("bse", "F1") == before

def test_blank_document_stores_no_chunks() -> None:
    repo = InMemoryChunkRepository()
    service = ProcessFiling(InMemoryDocumentLoader({Key: ["", " "]}), repo, max_chars=20)

    assert service.execute(FILING) == 0
    assert repo.list_for_filing("bse", "F1") == []