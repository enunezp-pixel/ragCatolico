import chromadb
import sys
import os

db_path = "rag_biblia/chroma_db"
print(f"Connecting to {db_path}...")
try:
    client = chromadb.PersistentClient(path=db_path)
    print("Listing collections...")
    cols = client.list_collections()
    print(f"Collections: {[c.name for c in cols]}")
    
    print("Getting 'biblia' collection...")
    col = client.get_collection("biblia")
    print(f"Count: {col.count()}")
    print("Done diagnostic.")
except Exception as e:
    print(f"CRASH: {e}")
    import traceback
    traceback.print_exc()
