import chromadb
import pickle
import sys
import os
import gc

# Force utf-8 stdout
sys.stdout.reconfigure(encoding='utf-8')

CHROMA_PATH = "rag_biblia/chroma_db"
INPUT_FILE = "catecismo_embeddings.pkl"

def main():
    print("ROCKET [REPAIR] Re-creating collection to avoid memory pressure...", flush=True)
    
    try:
        print("   Connecting to DB (Minimal)...", flush=True)
        # Try to connect without loading indexes if possible? No, standard client.
        client = chromadb.PersistentClient(path=CHROMA_PATH)
        
        # Check if we should wipe it
        print("   Fetching collection list...", flush=True)
        cols = client.list_collections()
        print(f"   Collections found: {[c.name for c in cols]}")
        
        # If it crashes here, the problem is persistent.
    except Exception as e:
        print(f"CRASH during client creation: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    main()
