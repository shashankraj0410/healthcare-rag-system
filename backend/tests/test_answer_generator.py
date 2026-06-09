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
# Build medical entry list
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
# Vector components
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
# Answer Generator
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
# Query
# ----------------------------------

result = generator.answer(
    "What is hernia"
)

# ----------------------------------
# Output
# ----------------------------------

print()

print("DETECTED SECTION")
print("=" * 60)

print(
    result["detected_section"]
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

entity = (
    entity_extractor.extract_entity(
        "what is hernia"
    )
)

print(entity)

collection = chroma_manager.get_collection(
    settings.CHROMA_COLLECTION
)

results = collection.get()

print(
    len(results["metadatas"])
)

results = collection.get(
    where={
        "entry_name": "Hernia"
    }
)

print(
    len(results["ids"])
)
