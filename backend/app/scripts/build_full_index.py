from app.utils.logger import logger
from app.utils.config import settings

from app.ingestion.pdf_parser import PDFParser
from app.ingestion.toc_extractor import TOCExtractor
from app.ingestion.medical_entry_extractor import (
    MedicalEntryExtractor
)
from app.ingestion.section_extractor import (
    SectionExtractor
)
from app.ingestion.chunker import (
    MedicalChunker
)

from app.vectorstore.embedding_generator import (
    EmbeddingGenerator
)

from app.vectorstore.chroma_manager import (
    ChromaManager
)

from app.vectorstore.index_builder import (
    IndexBuilder
)


PDF_PATH = (
    "../docs/"
    "The-Gale-Encyclopedia-of-Medicine-3rd-Edition.pdf"
)


def main():

    logger.info("=" * 80)
    logger.info("FULL INDEX BUILD STARTED")
    logger.info("=" * 80)

    # ----------------------------------------
    # Extract entire PDF
    # ----------------------------------------

    parser = PDFParser(
        PDF_PATH
    )

    pages = parser.extract_pages()

    logger.info(
        f"Pages extracted: "
        f"{len(pages)}"
    )

    # ----------------------------------------
    # Build TOC page ranges
    # ----------------------------------------

    toc = TOCExtractor(
        PDF_PATH
    )

    entries = (
        toc.build_page_ranges()
    )

    logger.info(
        f"Medical entries: "
        f"{len(entries)}"
    )

    # ----------------------------------------
    # Build ALL articles
    # ----------------------------------------

    articles = (
        MedicalEntryExtractor(
            pages
        ).build_articles(
            entries
        )
    )

    logger.info(
        f"Articles built: "
        f"{len(articles)}"
    )

    # ----------------------------------------
    # Section extraction
    # ----------------------------------------

    articles = (
        SectionExtractor()
        .process_articles(
            articles
        )
    )

    logger.info(
        f"Sectioned articles: "
        f"{len(articles)}"
    )

    # ----------------------------------------
    # Chunking
    # ----------------------------------------

    chunks = (
        MedicalChunker()
        .process_articles(
            articles
        )
    )

    logger.info(
        f"Chunks generated: "
        f"{len(chunks)}"
    )

    # ----------------------------------------
    # Vector Store
    # ----------------------------------------

    embedding_generator = (
        EmbeddingGenerator()
    )

    chroma_manager = (
        ChromaManager(
            settings.CHROMA_DB_PATH
        )
    )

    index_builder = (
        IndexBuilder(
            chroma_manager=
                chroma_manager,

            embedding_generator=
                embedding_generator,

            collection_name=
                settings.CHROMA_COLLECTION
        )
    )

    logger.info(
        "Building vector index..."
    )

    index_builder.build_index(
        chunks=chunks,
        reset_collection=True
    )

    final_count = (
        chroma_manager
        .count_documents(
            settings.CHROMA_COLLECTION
        )
    )

    logger.info("=" * 80)

    logger.info(
        f"FINAL VECTOR COUNT: "
        f"{final_count}"
    )

    logger.info("=" * 80)


if __name__ == "__main__":
    main()