import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_collection("unofficial_guide")

def ask(question):
    embedding = model.encode(question).tolist()

    results = collection.query(
        query_embeddings=[embedding],
        n_results=3
    )

    docs = results["documents"][0]
    sources = results["metadatas"][0]

    answer = "Based on the retrieved student reviews:\n\n"

    for doc, source in zip(docs, sources):
        answer += f"- {doc}\n"
        answer += f"  Source: {source['source']}\n\n"

    return answer