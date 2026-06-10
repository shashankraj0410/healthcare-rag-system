from typing import List, Optional
from rapidfuzz import process


from app.rag.medical_aliases import MEDICAL_ALIASES


class EntityExtractor:
    """
    Extract medical encyclopedia entry names
    from user queries.
    """

    def __init__(
        self,
        medical_entries: List[str]
    ):

        self.medical_entries = sorted(
            medical_entries,
            key=len,
            reverse=True
        )

    def extract_entity(
    self,
    query: str
):

     query_lower = query.lower()
     
     for alias, entity in(
            MEDICAL_ALIASES.items()
        ):
    
            if alias in query_lower:
    
                return entity
     
     
     # Exact match
 
     for entry in self.medical_entries:
 
         if entry.lower() in query_lower:
 
             return entry
         
    
         if len(query.split()) < 3:

           return None
     # Fuzzy match
 
     match = process.extractOne(
         query,
         self.medical_entries,
         score_cutoff=85
     )
     
     

     if match:
 
         entity = match[0]
 
         return entity
 
     return None
 
 