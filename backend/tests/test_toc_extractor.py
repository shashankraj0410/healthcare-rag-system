from pprint import pprint

from app.ingestion.toc_extractor import (
    TOCExtractor
)

pdf_path = (
    "../docs/"
    "The-Gale-Encyclopedia-of-Medicine-3rd-Edition.pdf"
)

extractor = TOCExtractor(pdf_path)

entries = extractor.build_page_ranges()

print("\nTOTAL MEDICAL ENTRIES")
print("=" * 60)

print(len(entries))

print("\nFIRST 20 ENTRIES")
print("=" * 60)

for entry in entries[:5]:
    pprint(entry)

print("\nACHALASIA ENTRY")
print("=" * 60)

for entry in entries:

    if entry["entry_name"] == "Achalasia":

        pprint(entry)
        break