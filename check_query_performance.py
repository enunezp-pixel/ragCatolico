import os
import time
import chromadb
from sentence_transformers import SentenceTransformer
import numpy as np

CHROMA_PATH = "/app/rag_biblia/chroma_db"
MODEL_NAME = "intfloat/multilingual-e5-small"

def test_query():
    print(f"Connecting to ChromaDB at {CHROMA_PATH}...")
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    col = client.get_collection("biblia")
    print(f"Collection count: {col.count()}")
    
    print(f"Loading model {MODEL_NAME}...")
    start_load = time.time()
    model = SentenceTransformer(MODEL_NAME)
    print(f"Model loaded in {time.time() - start_load:.2f}s")
    
    query_text = "query: ¿Qué es la fe?"
    print(f"Encoding query: '{query_text}'...")
    start_enc = time.time()
    query_embedding = model.encode([query_text], convert_to_numpy=True)[0]
    print(f"Encoding took {time.time() - start_enc:.2f}s")
    
    print("Performing ChromaDB query (top_k=60)...")
    start_query = time.time()
    results = col.query(
        query_embeddings=[query_embedding.tolist()],
        n_results=60
    )
    print(f"Query took {time.time() - start_query:.2f}s")
    
    if results['ids'] and results['ids'][0]:
        print(f"Found {len(results['ids'][0])} results.")
        for i in range(min(3, len(results['ids'][0]))):
            print(f"  - {results['metadatas'][0][i]['libro']} {results['metadatas'][0][i]['capitulo']}")
    else:
        print("No results found!")

if __name__ == "__main__":
    try:
        test_query()
    except Exception as e:
        print(f"ERROR: {e}")
