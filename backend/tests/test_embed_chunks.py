from app.vectorstore.embedding_generator import (
    EmbeddingGenerator
)

generator = EmbeddingGenerator(
    "BAAI/bge-small-en-v1.5"
)

chunks = [
    {
        "chunk_id": "test_1",
        "text": "Achalasia affects swallowing."
    },
    {
        "chunk_id": "test_2",
        "text": "Acne is a skin condition."
    }
]

embedded = (
    generator.embed_chunks(
        chunks
    )
)

print()

print(
    "Number of Chunks:",
    len(embedded)
)

print()

print(
    "Embedding Dimension:",
    len(
        embedded[0]["embedding"]
    )
)

print()

print(
    embedded[0]["chunk"]["chunk_id"]
)