import chromadb

collection = chromadb.PersistentClient(
    path="chroma_db"
).get_collection("reliance")

tests = {
    "What climate risks does the company report?": [54, 58, 63],
    "What is credit risk for the company?": [129],
}

for k in (3, 8):
    hits = 0

    for question, expected in tests.items():
        results = collection.query(
            query_texts=[question],
            n_results=k
        )

        pages = [m["page"] for m in results["metadatas"][0]]

        print("\nQuestion:", question)
        print("Expected pages:", expected)
        print("Retrieved pages:", pages)

        if any(page in pages for page in expected):
            hits += 1

    print(f"Hit rate@{k}: {hits}/{len(tests)}")