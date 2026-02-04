
import chromadb
from pathlib import Path

def main():
    db_path = r"C:\Users\putam\.gemini\antigravity\playground\nodal-crater\rag_biblia\chroma_db"
    client = chromadb.PersistentClient(path=db_path)
    try:
        collection = client.get_collection("biblia")
        
        # Search for text "Laudato"
        results_laudato = collection.get(where_document={"$contains": "Laudato"}, limit=5)
        print(f"Search for 'Laudato': {len(results_laudato['ids'])} results found.")
        if results_laudato['ids']:
            print(f"Sample metadata: {results_laudato['metadatas'][0]}")
            
        # Search for text "Canon"
        results_canon = collection.get(where_document={"$contains": "Canon"}, limit=5)
        print(f"Search for 'Canon': {len(results_canon['ids'])} results found.")
        if results_canon['ids']:
            print(f"Sample metadata: {results_canon['metadatas'][0]}")
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    main()
