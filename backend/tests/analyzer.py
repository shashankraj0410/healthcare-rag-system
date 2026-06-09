import fitz

pdf_path = r"../docs/The-Gale-Encyclopedia-of-Medicine-3rd-Edition.pdf"
doc = fitz.open(pdf_path)

print("=" * 80)
print("PDF INFORMATION")
print("=" * 80)

print(f"Total Pages: {len(doc)}")

print("\n")

print("=" * 80)
print("TABLE OF CONTENTS (FIRST 100 ENTRIES)")
print("=" * 80)

toc = doc.get_toc()

if toc:
    for item in toc[:100]:
        print(item)
else:
    print("No TOC found.")

print("\n")

print("=" * 80)
print("FIRST 3 PAGES")
print("=" * 80)

for page_num in range(3):

    print("\n")
    print("=" * 80)
    print(f"PAGE {page_num + 1}")
    print("=" * 80)

    text = doc[page_num].get_text()

    print(text[:3000])

print("\n")

sample_pages = [50, 100, 500, 1000]

print("=" * 80)
print("SAMPLE PAGES")
print("=" * 80)

for page_num in sample_pages:

    if page_num < len(doc):

        print("\n")
        print("=" * 80)
        print(f"PAGE {page_num + 1}")
        print("=" * 80)

        text = doc[page_num].get_text()

        print(text[:3000])