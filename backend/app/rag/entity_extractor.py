from typing import List, Optional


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
    ) -> Optional[str]:

        query_lower = query.lower()

        for entry in self.medical_entries:

            if entry.lower() in query_lower:

                return entry

        return None