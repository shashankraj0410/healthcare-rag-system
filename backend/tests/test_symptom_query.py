from pprint import pprint

from app.rag.answer_generator import (
    AnswerGenerator
)

from app.rag.context_builder import (
    ContextBuilder
)

from app.rag.gemini_service import (
    GeminiService
)

from app.rag.entity_extractor import (
    EntityExtractor
)

from app.vectorstore.chroma_manager import (
    ChromaManager
)

from app.vectorstore.embedding_generator import (
    EmbeddingGenerator
)

from app.vectorstore.retriever import (
    MedicalRetriever
)

from app.ingestion.toc_extractor import (
    TOCExtractor
)

from app.utils.config import (
    settings
)

# ----------------------------------
# Medical Entries
# ----------------------------------

toc = TOCExtractor(
    "../docs/The-Gale-Encyclopedia-of-Medicine-3rd-Edition.pdf"
)

entries = (
    toc.build_page_ranges()
)

medical_entries = [
    entry["entry_name"]
    for entry in entries
]

entity_extractor = (
    EntityExtractor(
        medical_entries
    )
)

# ----------------------------------
# Vector Components
# ----------------------------------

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

# ----------------------------------
# Generator
# ----------------------------------

generator = (
    AnswerGenerator(
        retriever=retriever,

        context_builder=
            ContextBuilder(),

        gemini_service=
            GeminiService(),

        entity_extractor=
            entity_extractor
    )
)

# ----------------------------------
# Symptom Query
# ----------------------------------

result = generator.answer(
    "My child has fever and cough for a week"
)

print()

print("QUERY TYPE")
print("=" * 60)

print(
    result["query_type"]
)

print()

print("ANSWER")
print("=" * 60)

print(
    result["answer"]
)

print()

print("SOURCES")
print("=" * 60)

pprint(
    result["sources"]
)