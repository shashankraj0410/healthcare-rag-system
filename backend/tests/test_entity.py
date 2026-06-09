from app.api.dependencies import answer_generator

entity = (
    answer_generator.entity_extractor
    .extract_entity(
        "what is Alzheimer"
    )
)

print(entity)