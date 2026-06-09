from pprint import pprint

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

pdf_path = (
    "../docs/"
    "The-Gale-Encyclopedia-of-Medicine-3rd-Edition.pdf"
)

parser = PDFParser(pdf_path)

pages = parser.extract_pages(
    start_page=0,
    end_page=100
)

toc = TOCExtractor(pdf_path)

entries = toc.build_page_ranges()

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

print("\nTOTAL CHUNKS")
print("=" * 60)

print(len(chunks))

print("\nFIRST CHUNK")
print("=" * 60)

pprint(chunks[0])

print("\nTEXT SAMPLE")
print("=" * 60)

print(
    chunks[0]["text"][:1000]
)

print("+++++++++++++++")

print("FIRST 5 CHUNK IDS")

for chunk in chunks[:5]:

    print(
        chunk["chunk_id"],
        chunk["char_count"]
    )
    
    print()

print("LAST CHUNK")

print(
    chunks[-1]["chunk_id"]
)