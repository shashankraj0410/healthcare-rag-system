from app.vectorstore.embedding_model import embedding_model
from app.llm.gemini_client import client
from app.utils.config import settings

print("Testing Embeddings...")

embedding = embedding_model.encode(
    "What is diabetes?"
)

print(len(embedding))

print("\nTesting Gemini...")

response = client.models.generate_content(
    model=settings.MODEL_NAME,
    contents="What is hypertension?"
)

print(response.text[:300])

print("\nEverything Working!")