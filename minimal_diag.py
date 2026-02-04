import chromadb
import sys
import os

db_path = "/app/rag_biblia/chroma_db"
print(f"--- DIAGNOSTIC START ---")
print(f"Checking access to: {db_path}")

try:
    if not os.path.exists(db_path):
        print(f"ERROR: Path {db_path} does not exist.")
    else:
        print(f"Path exists. Files: {os.listdir(db_path)}")
        
    print("Attempting to initialize PersistentClient...")
    client = chromadb.PersistentClient(path=db_path)
    print("SUCCESS: Client initialized.")
    
    print("Listing collections...")
    collections = client.list_collections()
    print(f"Found {len(collections)} collections: {[c.name for c in collections]}")
    
    if any(c.name == "biblia" for c in collections):
        print("Getting 'biblia' collection...")
        col = client.get_collection("biblia")
        print(f"Collection 'biblia' element count: {col.count()}")
    else:
        print("WARNING: 'biblia' collection not found.")
        
except Exception as e:
    print(f"CRASH: {type(e).__name__}: {e}")
    import traceback
    traceback.print_exc()

print(f"--- DIAGNOSTIC END ---")
