from typing import Dict

from app.utils.logger import logger


class SessionMemory:

    def __init__(self):

        self.sessions: Dict = {}

    def save_entity(
        self,
        session_id: str,
        entity: str
    ):

        if session_id not in self.sessions:

            self.sessions[
                session_id
            ] = {}

        self.sessions[
            session_id
        ]["last_entity"] = entity

        logger.info(
            f"Session {session_id} "
            f"saved entity: {entity}"
        )

    def get_entity(
        self,
        session_id: str
    ):

        return (
            self.sessions
            .get(
                session_id,
                {}
            )
            .get(
                "last_entity"
            )
        )

    def clear_session(
        self,
        session_id: str
    ):

        self.sessions.pop(
            session_id,
            None
        )