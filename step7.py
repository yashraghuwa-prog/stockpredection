
import chromadb
from google import genai
import time

collection = chromadb.PersistentClient(
    path="chroma_db"
).get_collection("reliance")

client = genai.Client()


def search_report(question):

    results = collection.query(
        query_texts=[question],
        n_results=8
    )

    context = ""

    for doc, meta in zip(
        results["documents"][0],
        results["metadatas"][0]
    ):
        context += f"[Page {meta['page']}] {doc}\n"

    prompt = f"""
    You are a financial research assistant.

    Answer the question using ONLY the information provided
    in the context below.

    Instructions:
    1. Do not use outside knowledge.
    2. Cite the page number for every important claim.
    3. If the answer cannot be found in the context,
       say "I don't know".
    4. Do not make up information.

    Context: {context}
    Question: {question}
    """

    models = ["gemini-3.5-flash-lite", "gemini-3.8-flash"]

    for model in models:
        try:
            response = client.interactions.create(
                model=model,
                input=prompt
            )

            return response.output_text

        except Exception as e:
            print(f"{model} failed: {e}")
            time.sleep(5)

    return "All attempts failed. Please try again later."


if __name__ == "__main__":
    print(search_report(input("Ask: ")))
