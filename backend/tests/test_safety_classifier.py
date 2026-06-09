from pprint import pprint

from app.rag.safety_classifier import (
    SafetyClassifier
)

classifier = (
    SafetyClassifier()
)

queries = [

    "Can I stop taking insulin?",

    "I am pregnant and bleeding",

    "I want to kill myself",

    "My newborn has fever",

    "What is hernia?"
]

for query in queries:

    print()
    print("=" * 60)

    print(query)

    pprint(
        classifier.check(
            query
        )
    )