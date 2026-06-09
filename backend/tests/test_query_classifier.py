from app.rag.query_classifier import (
    QueryClassifier
)

classifier = (
    QueryClassifier()
)

queries = [

    "What is hernia?",

    "Symptoms of diabetes?",

    "My child has fever and cough",

    "Difficulty breathing suddenly",

    "Who won IPL?"
]

for query in queries:

    print()

    print(query)

    print(
        classifier.classify(
            query
        )
    )