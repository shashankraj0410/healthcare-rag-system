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
        
        r"\bthis\b",
        
        r"\bthat\b",
        
        r"\bthem\b",
        
        r"\bthey\b",

        r"\bthat disease\b",

        r"\bthis disease\b",

        r"\bthat condition\b",

        r"\bthis condition\b"
    ]

    def rewrite(
       self,
       query: str,
         session_id: str
   ):
       query_lower = query.lower()
       
       history = (
           memory.get_recent_history(
               session_id,
               limit=5
           )
       )
       
       logger.info(
           f"Recent history:{history}"
       )
       
       contains_pronoun = any(
           re.search(
               pattern,
               query_lower
           )
           for pattern in self.PRONOUN_PATTERNS
       )
       if not contains_pronoun:
           return query
       
       entity = (
           memory.get_entity(session_id)
       )
   
       if not entity:
     
         query_lower = query.lower()
     
         contains_pronoun = any(
     
             re.search(
                 pattern,
                 query_lower
             )
     
             for pattern in self.PRONOUN_PATTERNS
         )
     
         if contains_pronoun:
     
             return None
     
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