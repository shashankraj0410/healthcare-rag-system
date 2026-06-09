from app.utils.config import settings

from app.vectorstore.chroma_manager import (
    ChromaManager
)

chroma_manager = (
    ChromaManager(
        settings.CHROMA_DB_PATH
    )
)

print(
    chroma_manager.count_documents(
        settings.CHROMA_COLLECTION
    )
)