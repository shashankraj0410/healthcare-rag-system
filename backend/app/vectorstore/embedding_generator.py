from typing import Dict, List

import numpy as np

from app.utils.logger import logger
from app.vectorstore.embedding_model import (
    get_embedding_model
)


class EmbeddingGenerator:
    """
    Generate embeddings using the shared
    singleton embedding model.

    Features:
    - Single model load
    - Batch embedding
    - Query embedding
    - Chunk embedding
    """

    def __init__(self):

        self.model = get_embedding_model()

        self.embedding_dimension = (
            self.model.get_embedding_dimension()
        )

        logger.info(
            f"Embedding dimension: "
            f"{self.embedding_dimension}"
        )

    def generate_embedding(
        self,
        text: str
    ) -> np.ndarray:

        return self.model.encode(
            text,
            normalize_embeddings=True
        )

    def generate_embeddings(
        self,
        texts: List[str]
    ) -> np.ndarray:

        return self.model.encode(
            texts,
            normalize_embeddings=True,
            show_progress_bar=True
        )

    def embed_chunks(
        self,
        chunks: List[Dict]
    ) -> List[Dict]:

        logger.info(
            f"Generating embeddings for "
            f"{len(chunks)} chunks"
        )

        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = (
            self.generate_embeddings(
                texts
            )
        )

        results = []

        for chunk, embedding in zip(
            chunks,
            embeddings
        ):

            results.append(
                {
                    **chunk,
                    "embedding": embedding
                }
            )

        return results