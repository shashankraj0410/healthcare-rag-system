from pprint import pprint

from app.ingestion.pdf_parser import PDFParser

pdf_path = (
    "../docs/"
    "The-Gale-Encyclopedia-of-Medicine-3rd-Edition.pdf"
)

parser = PDFParser(pdf_path)

metadata = parser.get_metadata()

print("\nPDF METADATA")
print("=" * 60)

pprint(metadata)

pages = parser.extract_pages(
    start_page=50,
    end_page=52
)

print("\nPAGE SAMPLE")
print("=" * 60)

for page in pages:

    print(
        f"\nPage: {page['page_number']}"
    )

    print(
        f"Characters: {page['char_count']}"
    )

    print(
        page["text"][:1000]
    )