import chromadb
from google import genai

collection = chromadb.PersistentClient(path="chroma_db").get_collection("reliance")
client = genai.Client()   # reads GEMINI_API_KEY

question = input("Ask: ")
results = collection.query(query_texts=[question], n_results=8)

context = ""
for doc, meta in zip(results["documents"][0], results["metadatas"][0]):
    context+=f"[page{meta['page']}]{doc}\n"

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

response = client.interactions.create(model="gemini-3.8-flash", input=prompt)
print(response.output_text)