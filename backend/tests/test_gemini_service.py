from app.rag.gemini_service import (
    GeminiService
)

gemini = GeminiService()

response = gemini.generate(
    "What is hypertension?"
)

print(response)