from app.vectorstore.embedding_generator import (
    EmbeddingGenerator
)

generator = EmbeddingGenerator(
    "BAAI/bge-small-en-v1.5"
)

sample_text = """
Achalasia is a disorder of the esophagus.
"""

embedding = (
    generator.generate_embedding(
        sample_text
    )
)

print()

print(
    "Embedding Shape:",
    embedding.shape
)

print()

print(
    "Embedding Dimension:",
    generator.embedding_dimension
)

print()

print(
    "First 10 Values:"
)

print(
    embedding[:10]
)
print