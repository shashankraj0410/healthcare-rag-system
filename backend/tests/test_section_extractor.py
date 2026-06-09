from pprint import pprint

from app.ingestion.pdf_parser import PDFParser
from app.ingestion.toc_extractor import TOCExtractor
from app.ingestion.medical_entry_extractor import (
    MedicalEntryExtractor
)
from app.ingestion.section_extractor import (
    SectionExtractor
)

pdf_path = (
    "../docs/"
    "The-Gale-Encyclopedia-of-Medicine-3rd-Edition.pdf"
)

# Parse

parser = PDFParser(pdf_path)

pages = parser.extract_pages(
    start_page=0,
    end_page=100
)

# TOC

toc = TOCExtractor(
    pdf_path
)

entries = toc.build_page_ranges()

# Articles

article_extractor = (
    MedicalEntryExtractor(
        pages
    )
)

articles = (
    article_extractor.build_articles(
        entries[:20]
    )
)

# Sections

section_extractor = (
    SectionExtractor()
)

processed = (
    section_extractor.process_articles(
        articles
    )
)

sample = processed[0]

print("\nENTRY")
print("=" * 60)

print(sample["entry_name"])

print("\nSECTIONS")
print("=" * 60)

pprint(
    list(
        sample["sections"].keys()
    )
)

print("\nDEFINITION")
print("=" * 60)

print(
    sample["sections"]
    ["Definition"]
    ["text"][:1000]
)

print()

print(
    sample["sections"]
    ["Definition"]
    ["char_count"]
)

print("*****************************")
for article in processed[:20]:

    print("\n")
    print("=" * 80)

    print(article["entry_name"])

    print(list(article["sections"].keys()))
