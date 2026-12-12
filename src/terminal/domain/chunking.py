from dataclasses import dataclass

from terminal.domain.filing import Filing


@dataclass(frozen=True)
class Chunk:
    provider: str
    provider_filing_id: str
    chunk_index: int
    page: int
    text: str


def chunk_filing(filing: Filing, pages: list[str], max_chars: int) -> list[Chunk]:
    if max_chars <= 0:
        raise ValueError("max_chars must be positive")

    chunks: list[Chunk] = []
    index = 0
    for page_number, page_text in enumerate(pages, start=1):
        for piece in _split(page_text, max_chars):
            chunks.append(
                Chunk(
                    provider=filing.provider,
                    provider_filing_id=filing.provider_filing_id,
                    chunk_index=index,
                    page=page_number,
                    text=piece,
                )
            )
            index += 1
    return chunks


def _split(text: str, max_chars: int) -> list[str]:
    pieces: list[str] = []
    current = ""
    for word in text.split():
        while len(word) > max_chars:
            if current:
                pieces.append(current)
                current = ""
            pieces.append(word[:max_chars])
            word = word[max_chars:]
        candidate = f"{current} {word}" if current else word
        if len(candidate) <= max_chars:
            current = candidate
        else:
            pieces.append(current)
            current = word
    if current:
        pieces.append(current)
    return pieces
