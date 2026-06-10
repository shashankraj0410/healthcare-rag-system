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

# ==================================
# Build Medical Entries
# ==================================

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

# ==================================
# Vector Components
# ==================================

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

# ==================================
# Generator
# ==================================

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

# ==================================
# Metrics
# ==================================

total_questions = len(
    EVALUATION_DATASET
)

entity_correct = 0

section_correct = 0

hit1 = 0

hit3 = 0

hit5 = 0

# ==================================
# Evaluation Loop
# ==================================

for sample in EVALUATION_DATASET:

    question = (
        sample["question"]
    )

    expected_entity = (
        sample["expected_entity"]
    )

    expected_section = (
        sample["expected_section"]
    )

    result = (
        generator.answer(
            question=question,
            session_id="test_session"
        )
    )

    detected_entity = (
        result.get(
            "detected_entity"
        )
    )

    detected_section = (
        result.get(
            "detected_section"
        )
    )

    # -----------------------------
    # Entity Accuracy
    # -----------------------------

    if (
        detected_entity
        ==
        expected_entity
    ):

        entity_correct += 1

    # -----------------------------
    # Section Accuracy
    # -----------------------------

    if (
        detected_section
        ==
        expected_section
    ):

        section_correct += 1

    # -----------------------------
    # Hit@K
    # -----------------------------

    retrieved_entities = [

        source[
            "entry_name"
        ]

        for source in
        result["sources"]
    ]

    if (
        expected_entity
        in
        retrieved_entities[:1]
    ):

        hit1 += 1

    if (
        expected_entity
        in
        retrieved_entities[:3]
    ):

        hit3 += 1

    if (
        expected_entity
        in
        retrieved_entities[:5]
    ):

        hit5 += 1

# ==================================
# Report
# ==================================

print()

print("=" * 80)

print(
    "RETRIEVAL EVALUATION REPORT"
)

print("=" * 80)

print()

print(
    f"Total Questions: "
    f"{total_questions}"
)

print()

print(
    f"Entity Accuracy: "
    f"{entity_correct / total_questions:.2%}"
)

print(
    f"Section Accuracy: "
    f"{section_correct / total_questions:.2%}"
)

print()

print(
    f"Hit@1: "
    f"{hit1 / total_questions:.2%}"
)

print(
    f"Hit@3: "
    f"{hit3 / total_questions:.2%}"
)

print(
    f"Hit@5: "
    f"{hit5 / total_questions:.2%}"
)

print()

print("=" * 80)