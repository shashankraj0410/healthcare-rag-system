from app.rag.query_expander import (
    QueryExpander
)

expander = (
    QueryExpander()
)

result = expander.expand(
    {
        "symptoms": [
            "fever",
            "cough"
        ],

        "age_group":
            "child",

        "duration":
            "1 week",

        "severity":
            "high_fever"
    }
)

print(result)