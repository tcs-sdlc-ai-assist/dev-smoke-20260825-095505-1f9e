"""Split extracted text into overlapping deterministic sections."""


def chunk_text(text: str, chunk_size: int = 800, overlap: int = 120) -> list[str]:
    """Split text at word boundaries with a stable overlap.

    Args:
        text: Normalized source text.
        chunk_size: Maximum characters targeted for each section.
        overlap: Number of trailing characters retained in the next section.

    Returns:
        Non-empty ordered text chunks.

    Raises:
        ValueError: If size and overlap settings cannot advance processing.
    """
    if chunk_size <= 0 or overlap < 0 or overlap >= chunk_size:
        raise ValueError("Chunk overlap must be non-negative and smaller than chunk size")
    chunks: list[str] = []
    start = 0
    while start < len(text):
        end = min(len(text), start + chunk_size)
        if end < len(text):
            boundary = text.rfind(" ", start, end)
            if boundary > start:
                end = boundary
        chunk = text[start:end].strip()
        if chunk:
            chunks.append(chunk)
        if end >= len(text):
            break
        start = max(end - overlap, start + 1)
    return chunks