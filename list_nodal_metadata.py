
import chromadb
from pathlib import Path

def main():
    db_path = r"C:\Users\putam\.gemini\antigravity\playground\nodal-crater\rag_biblia\chroma_db"
    client = chromadb.PersistentClient(path=db_path)
    try:
        collections = client.list_collections()
        print(f"Collections in {db_path}:")
        for col in collections:
            print(f"- {col.name}")
            
        # Also check a subset of all metadatas to see what tags exist
        collection = client.get_collection("biblia")
        results = collection.get(limit=500, include=['metadatas'])
        unique_testamentos = set()
        unique_sources = set()
        for meta in results['metadatas']:
            unique_testamentos.add(meta.get('testamento'))
            unique_sources.add(meta.get('source'))
            
        print(f"\nUnique 'testamento' tags in first 500: {unique_testamentos}")
        print(f"Unique 'source' tags in first 500: {unique_sources}")
        
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
