from typing import Dict, List

from app.utils.logger import logger


class ContextBuilder:
    """
    Build LLM-ready context from retrieved chunks.

    Features:
    - Context chunk limiting
    - Context size limiting
    - Optional similarity display
    - Source attribution
    - LLM-friendly formatting
    """

    def __init__(
        self,
        max_context_chunks: int = 5,
        max_context_chars: int = 8000
    ):

        self.max_context_chunks = (
            max_context_chunks
        )

        self.max_context_chars = (
            max_context_chars
        )

    def build_context(
        self,
        retrieved_chunks: List[Dict],
        include_similarity: bool = False
    ) -> str:
        """
        Convert retrieved chunks into
        Gemini-friendly context.
        """

        logger.info(
            f"Building context from "
            f"{len(retrieved_chunks)} chunks"
        )

        context_parts = []

        selected_chunks = (
            retrieved_chunks[
                : self.max_context_chunks
            ]
        )

        for idx, chunk in enumerate(
            selected_chunks,
            start=1
        ):

            similarity_block = ""

            if include_similarity:

                similarity_block = (
                    f"\nSimilarity: "
                    f"{chunk['similarity']}"
                )

            context_parts.append(
                f"""
[SOURCE {idx}]

Medical Topic: {chunk['entry_name']}
Section: {chunk['section']}
Pages: {chunk['start_page']}-{chunk['end_page']}
Source Book: {chunk['source']}
{similarity_block}

Content:
{chunk['text']}
"""
            )

        context = "\n\n".join(
            context_parts
        )

        if len(context) > self.max_context_chars:

            logger.warning(
                f"Context truncated from "
                f"{len(context)} chars to "
                f"{self.max_context_chars} chars"
            )

            context = context[
                : self.max_context_chars
            ]

        logger.info(
            f"Final context size: "
            f"{len(context)} chars"
        )

        return context