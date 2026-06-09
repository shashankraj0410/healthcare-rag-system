from pprint import pprint

from app.ingestion.pdf_parser import PDFParser
from app.ingestion.document_analyzer import DocumentAnalyzer


pdf_path = (
    "../docs/"
    "The-Gale-Encyclopedia-of-Medicine-3rd-Edition.pdf"
)

parser = PDFParser(pdf_path)

pages = parser.extract_pages(
    start_page=50,
    end_page=55
)

analyzer = DocumentAnalyzer()

entries = analyzer.extract_entries(
    pages
)

print("\nTOTAL ENTRIES FOUND")
print("=" * 60)

print(len(entries))

for entry in entries[:10]:

    print("\n")
    pprint(
        {
            "entry_name": entry["entry_name"],
            "start_page": entry["start_page"],
            "end_page": entry["end_page"]
        }
    )