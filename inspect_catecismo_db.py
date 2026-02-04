import chromadb
import sys
import os

db_path = "/app/rag_biblia/chroma_db"
print(f"Connecting to DB at {db_path}...")

try:
    client = chromadb.PersistentClient(path=db_path)
    # List collections to be sure
    cols = client.list_collections()
    print(f"Collections found: {[c.name for c in cols]}")
    
    collection = client.get_collection("biblia")
    print(f"Total count: {collection.count()}")
    
    # Check specifically for Dogma
    print("\n--- Query specific for Dogma ---")
    try:
        # Simple get first to see if they exist
        catecismo_items = collection.get(where={"testamento": "Dogma"}, limit=5)
        print(f"Found {len(catecismo_items['ids'])} catecismo items via get()")
        if len(catecismo_items['ids']) > 0:
            print(f"Sample metadata: {catecismo_items['metadatas'][0]}")
            
        # Try query which failed
        results = collection.query(
            query_texts=["Dios"],
            n_results=1,
            where={"testamento": "Dogma"}
        )
        print("\nQuery success!")
        print(results)
    except Exception as e:
        print(f"\nQuery FAILED: {e}")
        import traceback
        traceback.print_exc()
        
except Exception as e:
    print(f"CRITICAL ERROR: {e}")