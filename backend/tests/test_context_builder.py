from app.rag.context_builder import (
    ContextBuilder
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

embedding_generator = (
    EmbeddingGenerator(
        "BAAI/bge-small-en-v1.5"
    )
)

chroma_manager = (
    ChromaManager(
        "./chroma_db"
    )
)

retriever = (
    MedicalRetriever(
        chroma_manager=
            chroma_manager,

        embedding_generator=
            embedding_generator,

        collection_name=
            "medical_knowledge"
    )
)

results = retriever.retrieve(
    "What is achalasia?"
)

context = (
    ContextBuilder()
    .build_context(
        results,
        include_similarity=True
    )
)

print(context)

print(
    "=" * 80
)

print(
    context
)

print()

print(
    "=" * 80
)