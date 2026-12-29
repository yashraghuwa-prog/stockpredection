from pypdf import PdfReader

reader = PdfReader("reliance_report.pdf")
pages = []

for number, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""

    # TODO 1
    pages.append({
        "page": number,
        "text": text
    })

# TODO 2
print("Total pages:", len(pages))

# TODO 3
print(pages[9]["text"][:500])

# TODO 4
short_pages = sum(
    1 for page in pages
    if len(page["text"].strip()) < 100
)

print("Pages with less than 100 characters:", short_pages)
