import chromadb
from sentence_transformers import SentenceTransformer
import sys

# Force utf-8 stdout
sys.stdout.reconfigure(encoding='utf-8')

db_path = "/app/rag_biblia/chroma_db"
query = "transubstanciación"
# E5 requires query prefix
query_input = f"query: {query}"
target_id = "CEC_1376"

print(f"Verifying E5 Retrieval for: '{query}'")
print(f"Target ID: {target_id}")

client = chromadb.PersistentClient(path=db_path)
try:
    collection = client.get_collection("biblia")
except Exception as e:
    print(f"Error getting collection: {e}")
    sys.exit(1)

model_name = "intfloat/multilingual-e5-small"
print(f"Loading model: {model_name}")
model = SentenceTransformer(model_name)

emb = model.encode([query_input]).tolist()

# Get top 50 results
results = collection.query(query_embeddings=emb, n_results=50)

found = False
print("\nTop 10 Results:")
for i, id in enumerate(results['ids'][0]):
    meta = results['metadatas'][0][i]
    dist = results['distances'][0][i]
    # Similarity = 1 - distance (approx for cosine)
    sim = 1.0 - dist
    
    if i < 10:
        print(f"{i+1}. [{meta.get('testamento', '?')}] {meta.get('libro', '?')} {meta.get('capitulo', '?')} (Sim: {sim:.4f})")
        
    if id == target_id:
        print(f"\n✅ FOUND {target_id} at Rank: {i+1} (Sim: {sim:.4f})")
        found = True
        break

if not found:
    print(f"\n❌ {target_id} NOT FOUND in Top 50.")
    
# Also check explicit distance again with the new DB encoding
# Fetch the target doc embedding from DB
target_res = collection.get(ids=[target_id], include=["embeddings"])
if target_res['ids']:
    # Calculate dot product manually
    import numpy as np
    stored_emb = np.array(target_res['embeddings'][0])
    q_emb = np.array(emb[0])
    
    dot = np.dot(stored_emb, q_emb)
    norm_s = np.linalg.norm(stored_emb)
    norm_q = np.linalg.norm(q_emb)
    cos_sim = dot / (norm_s * norm_q)
    print(f"\nExplicit Cosine Similarity (Query vs Stored): {cos_sim:.4f}")
else:
    print(f"\nTarget {target_id} not in DB yet (or not found).")
