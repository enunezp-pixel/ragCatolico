
import chromadb
from pathlib import Path

def main():
    db_path = r"C:\opt\ragBiblia\rag_biblia\chroma_db"
    client = chromadb.PersistentClient(path=db_path)
    try:
        collections = client.list_collections()
        print(f"Collections in {db_path}:")
        for col in collections:
            print(f"- {col.name}")
    except Exception as e:
        print(f"Error listing collections: {e}")

if __name__ == "__main__":
    main()
