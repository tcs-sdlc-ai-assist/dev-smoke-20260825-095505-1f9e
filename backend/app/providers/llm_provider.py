"""Define deterministic streaming language-model support."""

from abc import ABC, abstractmethod
from collections.abc import AsyncIterator


class LLMProvider(ABC):
    """Specify the answer streaming capability used by query orchestration."""

    @abstractmethod
    async def stream(self, prompt: str, answer: str) -> AsyncIterator[str]:
        """Yield answer fragments for a prepared prompt.

        Args:
            prompt: Grounding prompt supplied to the provider.
            answer: Deterministic answer selected by the application.

        Yields:
            Text fragments in display order.
        """
        yield ""


class DeterministicLLMProvider(LLMProvider):
    """Stream a supplied answer in repeatable word-sized fragments."""

    async def stream(self, prompt: str, answer: str) -> AsyncIterator[str]:
        """Yield a deterministic answer without contacting an external model.

        Args:
            prompt: Grounding prompt retained for provider compatibility.
            answer: Grounded response to stream.

        Yields:
            Whitespace-preserving answer fragments.
        """
        del prompt
        words = answer.split(" ")
        for index, word in enumerate(words):
            yield word if index == len(words) - 1 else f"{word} "
