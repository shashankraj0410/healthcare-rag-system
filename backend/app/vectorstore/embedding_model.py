from sentence_transformers import SentenceTransformer

from app.utils.config import settings
from app.utils.logger import logger

logger.info(
    f"Loading embedding model: "
    f"{settings.EMBEDDING_MODEL}"
)

embedding_model = SentenceTransformer(
    settings.EMBEDDING_MODEL
)

