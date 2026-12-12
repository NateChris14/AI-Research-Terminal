import pytest

from terminal.domain.chunking import chunk_filing
from tests.unit.factories import make_filing


def test_chunks_keep_filing_key_and_page_number() -> None:
    filing = make_filing()

    chunks = chunk_filing(filing, ["alpha beta", "gamma delta"], max_chars=100)

    assert len(chunks) == 2
    assert [c.page for c in chunks] == [1, 2]
    assert all(c.provider == "bse" for c in chunks)
    assert all(c.provider_filing_id == "F1" for c in chunks)


def test_no_chunk_exceeds_max_chars() -> None:
    chunks = chunk_filing(make_filing(), ["word " * 50], max_chars=20)

    assert len(chunks) > 1
    assert all(len(c.text) <= 20 for c in chunks)


def test_blank_pages_produce_no_chunks() -> None:
    chunks = chunk_filing(make_filing(), ["", "   \n  ", "real text"], max_chars=100)

    assert len(chunks) == 1
    assert chunks[0].page == 3


def test_chunk_indexes_are_sequential_across_pages() -> None:
    chunks = chunk_filing(make_filing(), ["one two", "three four"], max_chars=5)

    assert [c.chunk_index for c in chunks] == list(range(len(chunks)))


def test_oversized_word_is_hard_split() -> None:
    chunks = chunk_filing(make_filing(), ["x" * 25], max_chars=10)

    assert [c.text for c in chunks] == ["x" * 10, "x" * 10, "x" * 5]


def test_non_positive_max_chars_is_rejected() -> None:
    with pytest.raises(ValueError):
        chunk_filing(make_filing(), ["text"], max_chars=0)
