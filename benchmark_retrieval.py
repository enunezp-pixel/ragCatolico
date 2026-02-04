import time
import os
import chromadb
from sentence_transformers import SentenceTransformer

print("Cargando modelos...")
model = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
client = chromadb.PersistentClient(path="/app/rag_biblia/chroma_db")
col = client.get_collection(name="biblia")

query = "¿Qué dice Hebreos 11:1 sobre la fe?"

print("Embedding query...")
start = time.time()
q_emb = model.encode([query]).tolist()
print(f"Embedding time: {time.time() - start:.2f}s")

print("ChromaDB Query (top_k=100)...")
start = time.time()
res = col.query(query_embeddings=q_emb, n_results=100)
print(f"ChromaDB time: {time.time() - start:.2f}s")