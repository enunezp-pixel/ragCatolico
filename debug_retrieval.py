import chromadb
import logging
from sentence_transformers import SentenceTransformer

logging.basicConfig(level=logging.INFO)

CHROMA_PATH = "/app/rag_biblia/chroma_db"
EMBED_MODEL = "paraphrase-multilingual-MiniLM-L12-v2"

def main():
    print(f"Connecting to DB at {CHROMA_PATH}...")
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = client.get_collection("biblia")
    
    # 1. Check for specific IDs (assuming logic used formatted IDs, otherwise we search metadata)
    # The ingestion likely used IDs based on filename or just sequential. 
    # Let's try to find by metadata first.
    
    print("\n--- Diagnostic 1: Searching for Catechism 1374-1376 by Metadata ---")
    # IDs might be "Catecismo_1374" or similar? Or just checked metadatas.
    # We'll stick to a wide get first.
    
    # The previous prompt mentioned "Catecismo 1378". 
    # Let's look for items with metadata 'testamento'='Catecismo' and 'capitulo'='1376' (if numeral was stored as chapter)
    # Or maybe 'libro'='Catecismo'?
    
    # Let's search generically for metadata containing 1374
    results = collection.get(where={"testamento": "Catecismo"}, limit=1)
    if results['metadatas']:
        print(f"Sample metadata structure: {results['metadatas'][0]}")
    
    # Try query
    print("\n--- Diagnostic 2: Semantic Search for 'transubstanciación' ---")
    model = SentenceTransformer(EMBED_MODEL)
    emb = model.encode(["transubstanciación"]).tolist()
    
    query_res = collection.query(
        query_embeddings=emb,
        n_results=10,
        where={"testamento": "Catecismo"}
    )
    
    for i in range(len(query_res['ids'][0])):
        doc_id = query_res['ids'][0][i]
        meta = query_res['metadatas'][0][i]
        dist = query_res['distances'][0][i]
        doc = query_res['documents'][0][i][:100]
        print(f"[{i}] ID: {doc_id} | Dist: {dist:.4f} | Meta: {meta} | Text: {doc}...")

    # Check existence of specific relevant text
    print("\n--- Diagnostic 3: Keyword check in retrieved docs ---")
    found_keyword = False
    for doc_txt in query_res['documents'][0]:
        if "transubstanciación" in doc_txt.lower():
            found_keyword = True
            print(f"✅ Found keyword in text: {doc_txt[:100]}...")
            
    if not found_keyword:
        print("❌ Keyword 'transubstanciación' NOT found in top 10 results.")

if __name__ == "__main__":
    main()