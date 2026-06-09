from pprint import pprint

from app.rag.symptom_extractor import (
    SymptomExtractor
)

extractor = (
    SymptomExtractor()
)

result = (
    extractor.extract(
        "My 3 year child has fever of 102 and cough for a week"
    )
)

pprint(result)