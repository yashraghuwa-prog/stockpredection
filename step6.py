import json
import chromadb
with open("chunks.json") as f:
    chunks=json.load(f)

client=chromadb.PersistentClient(path="chroma_db")
collection=client.get_or_create_collection("reliance")    
for i in range(0,len(chunks),500):
    batch=chunks[i:i+500]
    collection.upsert(
        ids=[str(i+j) for j in range(len(batch))],
        documents=[c["text"] for c in batch],
        metadatas=[{"page":c["page"]} for c in batch]

    )
question = "What are the main risks for the company?"

result=collection.query(
    query_texts=[question],
    n_results=5
    )

for doc, meta in zip(result["documents"][0],result["metadatas"][0]):
    print("Page",meta["page"],":",doc[:200],"\n")
