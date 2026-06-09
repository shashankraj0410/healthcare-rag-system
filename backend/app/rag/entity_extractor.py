from typing import List, Optional
from rapidfuzz import process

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
 
     # Exact match
 
     for entry in self.medical_entries:
 
         if entry.lower() in query_lower:
 
             return entry
 
     # Fuzzy match
 
     match = process.extractOne(
         query,
         self.medical_entries,
         score_cutoff=80
     )
 
     if match:
 
         entity = match[0]
 
         return entity
 
     return None
 
 