
import chromadb
from pathlib import Path

def main():
    db_path = r"C:\Users\putam\.gemini\antigravity\playground\nodal-crater\rag_biblia\chroma_db"
    if not Path(db_path).exists():
        print(f"Error: Path {db_path} does not exist.")
        return

    client = chromadb.PersistentClient(path=db_path)
    try:
        collection = client.get_collection("biblia")
        
        # Check counts per 'testamento'
        # Since Chroma query filtering is simple, we might need multiple calls or just get all metadatas
        # But let's just count total and sample specifically for the new sources
        
        total = collection.count()
        print(f"Total fragments in collection 'biblia': {total}")
        
        for t in ["Antiguo Testamento", "Nuevo Testamento", "Dogma", "Canonico", "Enciclica"]:
            res = collection.get(where={"testamento": t}, limit=1)
            count = len(collection.get(where={"testamento": t})['ids']) # More efficient way if possible, but fine for diagnostic
            print(f"- {t}: {count} fragments")
            if res['metadatas']:
                print(f"  Sample metadata: {res['metadatas'][0]}")
                
    except Exception as e:
        print(f"Error checking collection: {e}")

if __name__ == "__main__":
    main()
