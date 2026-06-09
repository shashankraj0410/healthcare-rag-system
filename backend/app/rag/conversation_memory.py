from app.utils.logger import logger


class ConversationMemory:

    def __init__(self):

        self.last_entity = None

    def save_entity(
        self,
        entity: str
    ):

        if not entity:
            return

        self.last_entity = entity

        logger.info(
            f"Memory saved entity: "
            f"{entity}"
        )

    def get_entity(self):

        return self.last_entity
    
    def clear(self):
        logger.info(
            f"Clearing conversation memory."
        )

        self.last_entity = None
    
memory = ConversationMemory()