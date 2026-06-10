from tests.evaluation.entity_dataset import (
    ENTITY_DATASET
)

from app.api.dependencies import (
    answer_generator
)

correct = 0

for sample in ENTITY_DATASET:

    entity = (
        answer_generator
        .entity_extractor
        .extract_entity(
            sample["question"]
        )
    )

    expected = sample["expected"]

    print()

    print(
        f"QUESTION: "
        f"{sample['question']}"
    )

    print(
        f"EXPECTED: "
        f"{expected}"
    )

    print(
        f"PREDICTED: "
        f"{entity}"
    )

    if entity == expected:

        correct += 1

accuracy = (
    correct /
    len(ENTITY_DATASET)
) * 100

print()
print(
    f"ENTITY ACCURACY: "
    f"{accuracy:.2f}%"
)