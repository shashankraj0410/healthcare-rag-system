from app.llm.gemini_client import client
from app.utils.config import settings
from app.utils.logger import logger


class GeminiService:

    def __init__(
        self,
        model_name: str = None
    ):

        self.model_name = (
            model_name
            or settings.GEMINI_MODEL
        )

    def generate(
      self,
      prompt: str,
      temperature: float = 0.2
  ) -> str:
  
      # Validation
      if not prompt.strip():
  
          raise ValueError(
              "Prompt cannot be empty."
          )
  
      logger.info(
          f"Generating response with "
          f"{self.model_name}"
      )
  
      try:
  
          response = (
              client.models.generate_content(
                  model=self.model_name,
                  contents=prompt
              )
          )
  
          return response.text
  
      except Exception as e:
  
          logger.error(
              f"Gemini generation failed: "
              f"{e}"
          )
  
          raise