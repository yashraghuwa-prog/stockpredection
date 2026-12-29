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


import json
def chunk_text(text,size=1000,overlap=200):
    chunks=[]
    start=0
    while start<len(text):
        chunks.append(text[start:start+size])

        start+=size-overlap

    return chunks
all_chunks=[]

for page in pages:
    page_chunks=chunk_text(page["text"])

    for chunk in page_chunks:
        if chunk.strip():
            all_chunks.append({
                "page":page["page"],
                "text":chunk
            })

print("total chunks:",len(all_chunks))
with open("chunks.json","w") as f:
    json.dump(all_chunks,f,indent=2)

