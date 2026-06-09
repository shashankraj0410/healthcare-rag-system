from pathlib import Path
from typing import List

import chromadb
from chromadb.api.models.Collection import Collection

from app.utils.logger import logger


class ChromaManager:
    """
    Production-grade ChromaDB manager.

    Responsibilities:
    - Initialize persistent ChromaDB
    - Create collections
    - Load collections
    - Delete collections
    - Reset collections
    - List collections
    - Count documents
    - Health checks
    """

    def __init__(
        self,
        persist_directory: str
    ):

        self.persist_directory = Path(
            persist_directory
        )

        self.persist_directory.mkdir(
            parents=True,
            exist_ok=True
        )

        logger.info(
            f"Initializing ChromaDB at: "
            f"{self.persist_directory}"
        )

        self.client = chromadb.PersistentClient(
            path=str(
                self.persist_directory
            )
        )

    def get_or_create_collection(
        self,
        collection_name: str
    ) -> Collection:
        """
        Create collection if it does not exist.
        Otherwise load existing collection.
        """

        logger.info(
            f"Loading collection: "
            f"{collection_name}"
        )

        return self.client.get_or_create_collection(
            name=collection_name,
            metadata={
                "hnsw:space": "cosine"
            }
        )

    def get_collection(
        self,
        collection_name: str
    ) -> Collection:
        """
        Retrieve existing collection.
        """

        logger.info(
            f"Fetching collection: "
            f"{collection_name}"
        )

        return self.client.get_collection(
            collection_name
        )

    def delete_collection(
        self,
        collection_name: str
    ) -> None:
        """
        Delete collection.
        """

        logger.warning(
            f"Deleting collection: "
            f"{collection_name}"
        )

        self.client.delete_collection(
            collection_name
        )

    def list_collections(
        self
    ) -> List[str]:
        """
        List all collection names.
        """

        collections = (
            self.client.list_collections()
        )

        return [
            collection.name
            for collection in collections
        ]

    def collection_exists(
        self,
        collection_name: str
    ) -> bool:
        """
        Check whether collection exists.
        """

        return (
            collection_name
            in self.list_collections()
        )

    def reset_collection(
        self,
        collection_name: str
    ) -> Collection:
        """
        Delete and recreate collection.

        Useful when rebuilding indexes.
        """

        if self.collection_exists(
            collection_name
        ):

            logger.warning(
                f"Resetting collection: "
                f"{collection_name}"
            )

            self.delete_collection(
                collection_name
            )

        return self.get_or_create_collection(
            collection_name
        )

    def count_documents(
        self,
        collection_name: str
    ) -> int:
        """
        Count vectors/documents in collection.
        """

        collection = (
            self.get_collection(
                collection_name
            )
        )

        return collection.count()

    def reset_database(
        self
    ) -> None:
        """
        Delete all collections.
        Development utility.
        """

        logger.warning(
            "Resetting entire ChromaDB"
        )

        collections = (
            self.list_collections()
        )

        for collection_name in collections:

            self.delete_collection(
                collection_name
            )

    def health_check(
        self
    ) -> bool:
        """
        Verify ChromaDB is operational.
        """

        try:

            self.client.heartbeat()

            return True

        except Exception as e:

            logger.error(
                f"ChromaDB health check failed: "
                f"{e}"
            )

            return False