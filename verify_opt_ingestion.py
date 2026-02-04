
import chromadb
from pathlib import Path

def main():
    db_path = r"C:\opt\ragBiblia\rag_biblia\chroma_db"
    if not Path(db_path).exists():
        print(f"Error: Path {db_path} does not exist.")
        return

    client = chromadb.PersistentClient(path=db_path)
    try:
        collection = client.get_collection("biblia")
        
        total = collection.count()
        print(f"Total fragments in collection 'biblia': {total}")
        
        for t in ["Antiguo Testamento", "Nuevo Testamento", "Dogma", "Canonico", "Enciclica"]:
            try:
                # Count fragments with this 'testamento'
                res = collection.get(where={"testamento": t})
                count = len(res['ids'])
                print(f"- {t}: {count} fragments")
                if count > 0:
                    print(f"  Sample metadata: {res['metadatas'][0]}")
            except Exception as e:
                print(f"- {t}: Error counting: {e}")
                
    except Exception as e:
        print(f"Error checking collection: {e}")

if __name__ == "__main__":
    main()
