from google import genai

from app.utils.config import settings


client = genai.Client(
    api_key=settings.GEMINI_API_KEY
)