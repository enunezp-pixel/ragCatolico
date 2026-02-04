import chromadb
from sentence_transformers import SentenceTransformer
import sys

db_path = "/app/rag_biblia/chroma_db"
query = "¿Qué es la transubstanciación?"
target_id = "CEC_1376"

print(f"Searching for ID: {target_id} in query results for: '{query}'")

client = chromadb.PersistentClient(path=db_path)
collection = client.get_collection("biblia")
modelo = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')

emb = modelo.encode([query]).tolist()

# Get top 200 vector results
results = collection.query(query_embeddings=emb, n_results=200)

found = False
for i, id in enumerate(results['ids'][0]):
    if id == target_id:
        print(f"\n✅ FOUND {target_id} at Rank: {i+1}")
        print(f"Distance: {results['distances'][0][i]:.4f}")
        found = True
        break

if not found:
    print(f"\n❌ {target_id} NOT FOUND in Top 200.")
