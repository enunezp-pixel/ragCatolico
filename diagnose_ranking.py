import chromadb
from sentence_transformers import SentenceTransformer
import sys

db_path = "/app/rag_biblia/chroma_db"
query = "¿Qué es la transubstanciación?"

print(f"Diagnosing query: {query}")

client = chromadb.PersistentClient(path=db_path)
collection = client.get_collection("biblia")
modelo = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

emb = modelo.encode([query]).tolist()

# Get top 30 naive vector results
results = collection.query(query_embeddings=emb, n_results=30)

print("\nTop 30 Vector Results:")
for i, id in enumerate(results['ids'][0]):
    meta = results['metadatas'][0][i]
    dist = results['distances'][0][i]
    # content = results['documents'][0][i][:50]
    print(f"{i+1}. [{meta.get('testamento', '?')}] {meta.get('libro', '?')} {meta.get('capitulo', '?')} (Dist: {dist:.4f})")

catecismo_hits = [i for i, m in enumerate(results['metadatas'][0]) if m.get('testamento') == 'Catecismo' or m.get('libro') == 'Catecismo']
print(f"\nCatecismo hits in Top 30: {len(catecismo_hits)}")
if catecismo_hits:
    print(f"First Catecismo hit at rank: {catecismo_hits[0] + 1}")
else:
    print("No Catecismo hits in Top 30.")
