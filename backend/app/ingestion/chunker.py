
import re
from typing import Dict, List
import nltk

from app.utils.logger import logger


class MedicalChunker:
    """
    Production-grade section-aware chunker.

    Features:
    - Section-aware chunking
    - Sentence-aware chunking
    - Sentence overlap
    - Rich metadata
    - Stable chunk IDs
    - Citation-ready metadata
    """

    DEFAULT_SOURCE = "Gale Encyclopedia of Medicine"

    def __init__(
        self,
        chunk_size: int = 800,
        overlap_sentences: int = 1,
        source: str = DEFAULT_SOURCE
    ):
        self.chunk_size = chunk_size
        self.overlap_sentences = overlap_sentences
        self.source = source

    @staticmethod
    def _slugify(text: str) -> str:
        """
        Convert text into a URL-safe slug.
        """

        text = text.lower()

        text = re.sub(
            r"[^a-z0-9]+",
            "_",
            text
        )

        return text.strip("_")

    def _sentence_split(
        self,
        text: str
    ) -> List[str]:
        """
        Split text into sentences.

        Falls back to regex if NLTK resources
        are unavailable.
        """

        text = text.replace("\n", " ").strip()

        try:
            return nltk.sent_tokenize(text)

        except LookupError:

            logger.warning(
                "NLTK punkt not found. "
                "Using regex sentence splitter."
            )

            sentences = re.split(
                r"(?<=[.!?])\s+",
                text
            )

            return [
                s.strip()
                for s in sentences
                if s.strip()
            ]

    def _split_long_sentence(
        self,
        sentence: str
    ) -> List[str]:
        """
        Handle extremely long sentences that
        exceed chunk size.
        """

        if len(sentence) <= self.chunk_size:
            return [sentence]

        pieces = []

        start = 0

        while start < len(sentence):

            end = start + self.chunk_size

            pieces.append(
                sentence[start:end]
            )

            start = end

        return pieces

    def _build_chunks(
        self,
        sentences: List[str]
    ) -> List[str]:
        """
        Build sentence-aware chunks.
        """

        if not sentences:
            return []

        expanded_sentences = []

        for sentence in sentences:
            expanded_sentences.extend(
                self._split_long_sentence(
                    sentence
                )
            )

        chunks = []

        current_chunk = []
        current_length = 0

        for sentence in expanded_sentences:

            sentence_length = len(sentence)

            if (
                current_length + sentence_length
                > self.chunk_size
                and current_chunk
            ):

                chunks.append(
                    " ".join(current_chunk)
                )

                overlap = current_chunk[
                    -self.overlap_sentences:
                ]

                current_chunk = overlap.copy()

                current_length = len(
                    " ".join(current_chunk)
                )

            current_chunk.append(sentence)

            current_length += (
                sentence_length + 1
            )

        if current_chunk:

            chunks.append(
                " ".join(current_chunk)
            )

        return chunks

    def chunk_article(
        self,
        article: Dict
    ) -> List[Dict]:
        """
        Chunk a single article.
        """

        chunks = []

        entry_id = article["entry_id"]
        entry_name = article["entry_name"]

        start_page = article["start_page"]
        end_page = article["end_page"]

        sections = article["sections"]

        for section_name, section_data in sections.items():

            section_text = section_data["text"]

            section_slug = (
                self._slugify(
                    section_name
                )
            )

            sentences = self._sentence_split(
                section_text
            )

            split_chunks = self._build_chunks(
                sentences
            )

            total_chunks = len(
                split_chunks
            )

            for idx, chunk_text in enumerate(
                split_chunks,
                start=1
            ):

                chunk_id = (
                    f"{entry_id}_"
                    f"{section_slug}_"
                    f"{idx}"
                )

                chunks.append(
                    {
                        "chunk_id": chunk_id,

                        "entry_id": entry_id,

                        "entry_name": entry_name,

                        "section": section_name,

                        "section_slug": section_slug,

                        "chunk_index": idx,

                        "total_chunks_in_section":
                            total_chunks,

                        "start_page": start_page,

                        "end_page": end_page,

                        "source": self.source,

                        "text": chunk_text,

                        "char_count": len(
                            chunk_text
                        )
                    }
                )

        return chunks

    def process_articles(
        self,
        articles: List[Dict]
    ) -> List[Dict]:
        """
        Chunk all articles.
        """

        logger.info(
            f"Chunking {len(articles)} articles"
        )

        all_chunks = []

        for article in articles:

            article_chunks = (
                self.chunk_article(
                    article
                )
            )

            all_chunks.extend(
                article_chunks
            )

        logger.info(
            f"Generated {len(all_chunks)} chunks"
        )

        return all_chunks

