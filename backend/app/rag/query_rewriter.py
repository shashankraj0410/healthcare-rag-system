import re
from app.utils.logger import (
    logger
)

from app.rag.conversation_memory import (
    memory
)


class QueryRewriter:

    PRONOUN_PATTERNS = [

        r"\bits\b",

        r"\bit\b",

        r"\bthat disease\b",

        r"\bthis disease\b",

        r"\bthat condition\b",

        r"\bthis condition\b"
    ]

    def rewrite(
       self,
       query: str
   ):
   
       entity = (
           memory.get_entity()
       )
   
       if not entity:
   
           return query
   
       query_lower = (
           query.lower()
       )
   
       rewritten_query = query
   
       if (
           "its symptoms" in query_lower
           or "symptoms of it" in query_lower
       ):
   
           rewritten_query = (
               f"What are symptoms of "
               f"{entity}"
           )
   
       elif (
           "its treatment" in query_lower
           or "treated" in query_lower
       ):
   
           rewritten_query = (
               f"What is treatment of "
               f"{entity}"
           )
   
       elif (
           "its diagnosis" in query_lower
           or "diagnosed" in query_lower
       ):
   
           rewritten_query = (
               f"How is {entity} diagnosed"
           )
   
       elif (
           "cause" in query_lower
           or "causes" in query_lower
       ):
   
           rewritten_query = (
               f"What causes {entity}"
           )
   
       elif (
           "prevent" in query_lower
           or "prevention" in query_lower
       ):
   
           rewritten_query = (
               f"How can {entity} be prevented"
           )
   
       elif (
           "prognosis" in query_lower
           or "outlook" in query_lower
       ):
   
           rewritten_query = (
               f"What is the prognosis of "
               f"{entity}"
           )
   
       elif (
           "complication" in query_lower
           or "complications" in query_lower
       ):
   
           rewritten_query = (
               f"What are complications of "
               f"{entity}"
           )
   
       logger.info(
           f"Memory entity: {entity}"
       )
   
       logger.info(
           f"Rewritten query: "
           f"{rewritten_query}"
       )
   
       return rewritten_query