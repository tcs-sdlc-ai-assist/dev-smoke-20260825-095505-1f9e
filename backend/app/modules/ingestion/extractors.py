"""Extract deterministic plaintext from supported upload formats."""

from html.parser import HTMLParser
from pathlib import Path


class UnsupportedDocumentError(ValueError):
    """Signal that an uploaded file type cannot be processed."""


class EmptyDocumentError(ValueError):
    """Signal that extraction produced no searchable text."""


class _TextExtractor(HTMLParser):
    """Collect visible text from a simple HTML document."""

    def __init__(self) -> None:
        """Initialize the text collector."""
        super().__init__()
        self.parts: list[str] = []

    def handle_data(self, data: str) -> None:
        """Collect text nodes encountered by the parser.

        Args:
            data: Text content from the current HTML node.
        """
        self.parts.append(data)


def extract_text(filename: str, content: bytes) -> str:
    """Extract normalized text from a supported file.

    Args:
        filename: Original upload filename used to determine format.
        content: Raw uploaded bytes.

    Returns:
        Non-empty normalized plaintext.

    Raises:
        UnsupportedDocumentError: If the file extension is unsupported.
        EmptyDocumentError: If decoded content contains no text.
    """
    extension = Path(filename).suffix.lower()
    if extension not in {".txt", ".md", ".html", ".htm"}:
        raise UnsupportedDocumentError("Only .txt, .md, and .html documents are supported")
    text = content.decode("utf-8", errors="replace")
    if extension in {".html", ".htm"}:
        parser = _TextExtractor()
        parser.feed(text)
        text = " ".join(parser.parts)
    normalized = " ".join(text.split())
    if not normalized:
        raise EmptyDocumentError("Document does not contain extractable text")
    return normalized