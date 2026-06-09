from typing import Dict, List

from app.utils.logger import logger
from app.vectorstore.chroma_manager import (
    ChromaManager
)
from app.vectorstore.embedding_generator import (
    EmbeddingGenerator
)


class MedicalRetriever:
    """
    Production-grade semantic retriever.

    Responsibilities:
    - Convert query to embedding
    - Search ChromaDB
    - Apply metadata filters
    - Return ranked chunks
    """

    def __init__(
        self,
        chroma_manager: ChromaManager,
        embedding_generator: EmbeddingGenerator,
        collection_name: str
    ):

        self.chroma_manager = (
            chroma_manager
        )

        self.embedding_generator = (
            embedding_generator
        )

        self.collection_name = (
            collection_name
        )

        self.collection = (
            self.chroma_manager
            .get_collection(
                collection_name
            )
        )

    def retrieve(
        self,
        query: str,
        top_k: int = 5,
        score_threshold: float = None,
        section: str = None,
        entry_name: str = None
    ) -> List[Dict]:

        logger.info(
            f"Retrieving for query: "
            f"{query}"
        )

        query_embedding = (
            self.embedding_generator
            .generate_embedding(
                query
            )
            .tolist()
        )

        query_kwargs = {
            "query_embeddings": [
                query_embedding
            ],
            "n_results": top_k
        }

        filters = []

        if section:

            logger.info(
                f"Filtering by section: "
                f"{section}"
            )

            filters.append(
                {
                    "section": section
                }
            )

        if entry_name:

            logger.info(
                f"Filtering by entry: "
                f"{entry_name}"
            )

            filters.append(
                {
                    "entry_name": entry_name
                }
            )

        if len(filters) == 1:

            query_kwargs["where"] = (
                filters[0]
            )

        elif len(filters) > 1:

            query_kwargs["where"] = {
                "$and": filters
            }

        logger.info(
            f"Executing Chroma query: "
            f"(tip_k={top_k}, "
            f"section={section}, "
            f"entry_name={entry_name}, "
            f"score_threshold={score_threshold})"
        )

        results = (
            self.collection.query(
                **query_kwargs
            )
        )

        retrieved_chunks = []

        documents = (
            results["documents"][0]
        )

        metadatas = (
            results["metadatas"][0]
        )

        distances = (
            results["distances"][0]
        )

        for doc, meta, distance in zip(
            documents,
            metadatas,
            distances
        ):

            similarity = (
                1 - distance
            )

            if (
                score_threshold
                is not None
                and similarity
                < score_threshold
            ):
                continue

            retrieved_chunks.append(
                {
                    "text": doc,

                    "similarity":
                        round(
                            similarity,
                            4
                        ),

                    **meta
                }
            )

        logger.info(
            f"Retrieved "
            f"{len(retrieved_chunks)} chunks"
        )

        logger.info(
            "Retrieved Sources:"
        )

        for chunk in retrieved_chunks:

            logger.info(
                f"{chunk['entry_name']} | "
                f"{chunk['section']} | "
                f"{chunk['similarity']}"
            )

        return retrieved_chunks