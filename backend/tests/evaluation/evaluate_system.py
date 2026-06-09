from tests.evaluation.evaluation_dataset import (
    EVALUATION_DATASET
)

from app.rag.answer_generator import (
    AnswerGenerator
)

from app.rag.context_builder import (
    ContextBuilder
)

from app.rag.gemini_service import (
    GeminiService
)

from app.rag.entity_extractor import (
    EntityExtractor
)

from app.vectorstore.chroma_manager import (
    ChromaManager
)

from app.vectorstore.embedding_generator import (
    EmbeddingGenerator
)

from app.vectorstore.retriever import (
    MedicalRetriever
)

from app.ingestion.toc_extractor import (
    TOCExtractor
)

from app.utils.config import (
    settings
)

# ----------------------------------
# Build Medical Entries
# ----------------------------------

toc = TOCExtractor(
    "../docs/The-Gale-Encyclopedia-of-Medicine-3rd-Edition.pdf"
)

entries = (
    toc.build_page_ranges()
)

medical_entries = [

    entry["entry_name"]

    for entry in entries
]

entity_extractor = (
    EntityExtractor(
        medical_entries
    )
)

# ----------------------------------
# Vector Components
# ----------------------------------

embedding_generator = (
    EmbeddingGenerator()
)

chroma_manager = (
    ChromaManager(
        settings.CHROMA_DB_PATH
    )
)

retriever = (
    MedicalRetriever(
        chroma_manager=
            chroma_manager,

        embedding_generator=
            embedding_generator,

        collection_name=
            settings.CHROMA_COLLECTION
    )
)

# ----------------------------------
# Generator
# ----------------------------------

generator = (
    AnswerGenerator(
        retriever=
            retriever,

        context_builder=
            ContextBuilder(),

        gemini_service=
            GeminiService(),

        entity_extractor=
            entity_extractor
    )
)

# ----------------------------------
# Evaluation
# ----------------------------------

for idx, sample in enumerate(
    EVALUATION_DATASET,
    start=1
):

    print()
    print("=" * 80)

    print(
        f"TEST {idx}"
    )

    print("=" * 80)

    result = (
        generator.answer(
            sample["question"]
        )
    )

    print()

    print(
        "QUESTION:"
    )

    print(
        sample["question"]
    )

    print()

    print(
        "QUERY TYPE:"
    )

    print(
        result.get(
            "query_type"
        )
    )

    print()

    print(
        "DETECTED ENTITY:"
    )

    print(
        result.get(
            "detected_entity"
        )
    )

    print()

    print(
        "DETECTED SECTION:"
    )

    print(
        result.get(
            "detected_section"
        )
    )

    print()

    print(
        "SOURCES:"
    )

    for source in result[
        "sources"
    ]:

        print(
            f"- "
            f"{source['entry_name']} "
            f"({source['section']})"
        )

    print()

    print(
        "ANSWER PREVIEW:"
    )

    print(
        result["answer"][:300]
    )