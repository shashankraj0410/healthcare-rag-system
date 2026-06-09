from pprint import pprint

from app.rag.reranker import (
    MedicalReranker
)

chunks = [

    {
        "entry_name":
            "Common cold",

        "similarity":
            0.75,

        "text":
            "children may have fever and cough"
    },

    {
        "entry_name":
            "Scrub typhus",

        "similarity":
            0.76,

        "text":
            "rash and fever"
    }
]

extraction = {

    "symptoms":
        [
            "fever",
            "cough"
        ],

    "age_group":
        "child",

    "severity":
        "high_fever"
}

reranker = (
    MedicalReranker()
)

results = (
    reranker.rerank(
        chunks,
        extraction
    )
)

pprint(results)