import os
import sys

print("Python version:", sys.version)
print("CWD:", os.getcwd())

try:
    import chromadb
    print("ChromaDB version:", chromadb.__version__)
except ImportError:
    print("CRITICAL: chromadb not found")
    sys.exit(1)

db_path = "/app/rag_biblia/chroma_db"
print(f"Checking path: {db_path}")
if os.path.exists(db_path):
    print("Path exists. Contents:", os.listdir(db_path))
else:
    print("CRITICAL: Path does not exist!")

print("Attempting PersistentClient...")
try:
    client = chromadb.PersistentClient(path=db_path)
    print("SUCCESS: Client created.")
    
    print("Attempting get_collection...")
    col = client.get_collection("biblia")
    print(f"SUCCESS: Collection found. Count: {col.count()}")
    
except Exception as e:
    print(f"FAILURE during connection: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print("Diagnostic complete.")
