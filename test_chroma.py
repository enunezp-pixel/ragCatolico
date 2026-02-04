import sys
import traceback

try:
    print("1. Importing chromadb...")
    import chromadb
    print("2. Creating client...")
    client = chromadb.PersistentClient(path="rag_biblia/chroma_db")
    print("3. Getting collection...")
    col = client.get_collection("biblia")
    print(f"4. Collection count: {col.count()}")
    print("SUCCESS!")
except Exception as e:
    print(f"ERROR: {e}")
    traceback.print_exc()
    sys.exit(1)
