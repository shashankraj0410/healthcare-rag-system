from pprint import pprint

from app.ingestion.pdf_parser import PDFParser
from app.ingestion.toc_extractor import TOCExtractor
from app.ingestion.medical_entry_extractor import (
    MedicalEntryExtractor
)

pdf_path = (
    "../docs/"
    "The-Gale-Encyclopedia-of-Medicine-3rd-Edition.pdf"
)

# Parse PDF

parser = PDFParser(pdf_path)

pages = parser.extract_pages(
    start_page=0,
    end_page=100
)

# Extract TOC

toc_extractor = TOCExtractor(
    pdf_path
)

entries = (
    toc_extractor
    .build_page_ranges()
)

# Build Articles

extractor = (
    MedicalEntryExtractor(
        pages
    )
)

articles = (
    extractor.build_articles(
        entries[:20]
    )
)

print("\nTOTAL ARTICLES")
print("=" * 60)

print(len(articles))

print("\nFIRST ARTICLE")
print("=" * 60)

pprint(
    {
        "entry_name":
            articles[0]["entry_name"],

        "entry_id":
            articles[0]["entry_id"],

        "char_count":
            articles[0]["char_count"]
    }
)

print("\nTEXT SAMPLE")
print("=" * 60)

print(
    articles[0]["clean_text"][:2000]
)
print("====================++++++++++++")
for article in articles[:5]:

    print("\n")
    print("=" * 80)

    print(article["entry_name"])

    print("=" * 80)

    print(article["clean_text"][:1000])