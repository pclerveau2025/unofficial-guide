from pathlib import Path
import chromadb
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")

client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(name="unofficial_guide")

folder = Path("documents")

for i, file in enumerate(folder.glob("*.txt")):
    text = file.read_text()
    embedding = model.encode(text).tolist()

    collection.add(
        ids=[str(i)],
        documents=[text],
        embeddings=[embedding],
        metadatas=[{"source": file.name}]
    )

print("Index built successfully.")