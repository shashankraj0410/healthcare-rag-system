from app.ingestion.chunker import (
    MedicalChunker
)
from app.ingestion.medical_entry_extractor import (
    MedicalEntryExtractor
)
from app.ingestion.pdf_parser import (
    PDFParser
)
from app.ingestion.section_extractor import (
    SectionExtractor
)
from app.ingestion.toc_extractor import (
    TOCExtractor
)

from app.vectorstore.chroma_manager import (
    ChromaManager
)
from app.vectorstore.embedding_generator import (
    EmbeddingGenerator
)
from app.vectorstore.index_builder import (
    IndexBuilder
)

pdf_path = (
    "../docs/"
    "The-Gale-Encyclopedia-of-Medicine-3rd-Edition.pdf"
)

parser = PDFParser(pdf_path)

pages = parser.extract_pages(
    start_page=0,
    end_page=100
)

entries = (
    TOCExtractor(pdf_path)
    .build_page_ranges()
)

articles = (
    MedicalEntryExtractor(
        pages
    ).build_articles(
        entries[:20]
    )
)

articles = (
    SectionExtractor()
    .process_articles(
        articles
    )
)

chunks = (
    MedicalChunker()
    .process_articles(
        articles
    )
)

embedding_generator = (
    EmbeddingGenerator(
        "BAAI/bge-small-en-v1.5"
    )
)

chroma_manager = (
    ChromaManager(
        "./chroma_db"
    )
)

builder = (
    IndexBuilder(
        chroma_manager=
            chroma_manager,

        embedding_generator=
            embedding_generator,

        collection_name=
            "medical_knowledge",

        batch_size=50
    )
)

builder.build_index(
    chunks
)

print()

print(
    "FINAL VECTOR COUNT:"
)

print(
    chroma_manager
    .count_documents(
        "medical_knowledge"
    )
)