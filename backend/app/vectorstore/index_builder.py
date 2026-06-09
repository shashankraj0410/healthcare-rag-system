from typing import Dict, List

from app.utils.logger import logger
from app.vectorstore.chroma_manager import (
    ChromaManager
)
from app.vectorstore.embedding_generator import (
    EmbeddingGenerator
)


class IndexBuilder:
    """
    Build ChromaDB index from chunks.
    """

    def __init__(
        self,
        chroma_manager: ChromaManager,
        embedding_generator: EmbeddingGenerator,
        collection_name: str,
        batch_size: int = 500
    ):

        self.chroma_manager = chroma_manager

        self.embedding_generator = (
            embedding_generator
        )

        self.collection_name = (
            collection_name
        )

        self.batch_size = batch_size

    @staticmethod
    def _prepare_metadata(
        chunk: Dict
    ) -> Dict:
        """
        Extract metadata that should be stored
        in ChromaDB.
        """

        return {
            "entry_id":
                chunk["entry_id"],

            "entry_name":
                chunk["entry_name"],

            "section":
                chunk["section"],

            "section_slug":
                chunk["section_slug"],

            "chunk_index":
                chunk["chunk_index"],

            "total_chunks_in_section":
                chunk[
                    "total_chunks_in_section"
                ],

            "start_page":
                chunk["start_page"],

            "end_page":
                chunk["end_page"],

            "source":
                chunk["source"]
        }

    def build_index(
        self,
        chunks: List[Dict],
        reset_collection: bool = True
    ) -> None:

        logger.info(
            f"Building index for "
            f"{len(chunks)} chunks"
        )

        if reset_collection:

            collection = (
                self.chroma_manager
                .reset_collection(
                    self.collection_name
                )
            )

        else:

            collection = (
                self.chroma_manager
                .get_or_create_collection(
                    self.collection_name
                )
            )

        total_chunks = len(chunks)

        for start in range(
            0,
            total_chunks,
            self.batch_size
        ):

            end = min(
                start + self.batch_size,
                total_chunks
            )

            batch = chunks[start:end]

            logger.info(
                f"Indexing batch "
                f"{start}-{end}"
            )

            embedded_chunks = (
                self.embedding_generator
                .embed_chunks(
                    batch
                )
            )

            ids = []
            documents = []
            embeddings = []
            metadatas = []

            for item in embedded_chunks:

                ids.append(
                    item["chunk_id"]
                )

                documents.append(
                    item["text"]
                )

                embedding = item["embedding"]
                
                if hasattr(embedding, "tolist"):

                    embedding = embedding.tolist()
                embeddings.append(
                    embedding
                )

                metadatas.append(
                    self._prepare_metadata(
                        item
                    )
                )

            collection.add(
                ids=ids,
                documents=documents,
                embeddings=embeddings,
                metadatas=metadatas
            )

        logger.info(
            f"Successfully indexed "
            f"{total_chunks} chunks"
        )

        final_count = (
            collection.count()
        )

        logger.info(
            f"Collection now contains "
            f"{final_count} vectors"
        )