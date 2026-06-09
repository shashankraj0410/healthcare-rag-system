from sentence_transformers import SentenceTransformer

from app.utils.config import settings
from app.utils.logger import logger


_model = None


import logging

logging.getLogger(
    "sentence_transformers"
).setLevel(
    logging.ERROR
)

logging.getLogger(
    "transformers"
).setLevel(
    logging.ERROR
)

logging.getLogger(
    "huggingface_hub"
).setLevel(
    logging.ERROR
)

def get_embedding_model():

    global _model

    if _model is None:

        logger.info(
            f"Loading embedding model: "
            f"{settings.EMBEDDING_MODEL}"
        )

        _model = SentenceTransformer(
            settings.EMBEDDING_MODEL
        )

    return _model