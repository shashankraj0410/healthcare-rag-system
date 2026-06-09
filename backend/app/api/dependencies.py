from app.utils.config import (
    settings
)

from app.vectorstore.embedding_generator import (
    EmbeddingGenerator
)

from app.vectorstore.chroma_manager import (
    ChromaManager
)

from app.vectorstore.retriever import (
    MedicalRetriever
)

from app.rag.context_builder import (
    ContextBuilder
)

from app.rag.gemini_service import (
    GeminiService
)

from app.rag.answer_generator import (
    AnswerGenerator
)

from app.rag.entity_extractor import (
    EntityExtractor
)

from app.ingestion.toc_extractor import (
    TOCExtractor
)

from app.utils.entity_cache import (
    EntityCache
)

def build_answer_generator():

    medical_entries = (
    EntityCache.load()
)

    entity_extractor = (
        EntityExtractor(
            medical_entries
        )
    )

    embedding_generator = (
        EmbeddingGenerator()
    )

    chroma_manager = (
        ChromaManager(
            settings.CHROMA_DB_PATH
        )
    )

    retriever = (
        MedicalRetriever(
            chroma_manager=
                chroma_manager,

            embedding_generator=
                embedding_generator,

            collection_name=
                settings.CHROMA_COLLECTION
        )
    )

    return AnswerGenerator(
        retriever=retriever,

        context_builder=
            ContextBuilder(),

        gemini_service=
            GeminiService(),

        entity_extractor=
            entity_extractor
    )


answer_generator = (
    build_answer_generator()
)