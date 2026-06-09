from pprint import pprint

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
    query="What is achalasia?",
    top_k=5
)

print()

print(
    "RESULT COUNT:"
)

print(
    len(results)
)

print()

for result in results:

    print(
        "\n" + "=" * 80
    )

    print(
        result["entry_name"]
    )

    print(
        result["section"]
    )

    print(
        result["similarity"]
    )

    print()

    print(
        result["text"][:500]
    )