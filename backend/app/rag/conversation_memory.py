from app.utils.logger import logger


class ConversationMemory:

    def __init__(self):

        self.sessions = {}

    def save_entity(
        self,
        session_id: str,
        entity: str
    ):

        if not entity:
            return

        if session_id not in self.sessions:

            self.sessions[session_id] = {
                "history": [],
                
            }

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
            .get(session_id, {})
            .get("last_entity")
        )

    def clear_session(
        self,
        session_id: str
    ):

        self.sessions.pop(
            session_id,
            None
        )

        logger.info(
            f"Session cleared: "
            f"{session_id}"
        )

    def clear_all(self):

        self.sessions.clear()

        logger.info(
            "All sessions cleared"
        )
    def add_question(
        self,
        session_id: str,
        question: str
    ):
    
        if session_id not in self.sessions:
    
            self.sessions[session_id] = {
    
                "history": []
            }
    
        if "history" not in self.sessions[session_id]:
    
            self.sessions[
                session_id
            ]["history"] = []
    
        self.sessions[
            session_id
        ]["history"].append(
            question
        )
    
        logger.info(
            f"Session {session_id} "
            f"stored question"
        )
        
    def get_history(
        self,
        session_id: str
    ):
    
        return (
            self.sessions
            .get(session_id, {})
            .get("history", [])
        )
    def get_recent_history(
        self,
        session_id: str,
        limit: int = 5
    ):
    
        history = (
            self.get_history(
                session_id
            )
        )
    
        return history[-limit:]
memory = ConversationMemory()