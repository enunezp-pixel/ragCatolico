import chromadb
import os

# Path inside the Docker container
CHROMA_PATH = "/app/rag_biblia/chroma_db"

def diagnose():
    try:
        if not os.path.exists(CHROMA_PATH):
            print(f"❌ Path {CHROMA_PATH} does not exist inside the container.")
            return

        client = chromadb.PersistentClient(path=CHROMA_PATH)
        collections = client.list_collections()
        
        col_names = [c.name for c in collections]
        print(f"Collections found: {col_names}")
        
        if "biblia" in col_names:
            coll = client.get_collection("biblia")
            total = coll.count()
            
            # Use where clause to verify models/data
            dogma = len(coll.get(where={"testamento": "Dogma"})["ids"])
            bible_ot = len(coll.get(where={"testamento": "Antiguo Testamento"})["ids"])
            bible_nt = len(coll.get(where={"testamento": "Nuevo Testamento"})["ids"])
            
            print(f"Total: {total}")
            print(f"Dogma: {dogma}")
            print(f"Bible OT: {bible_ot}")
            print(f"Bible NT: {bible_nt}")
            
            if total > 0:
                sample = coll.get(limit=1)
                print(f"Sample Content: {sample['documents'][0][:100]}...")
                print(f"Sample Metadata: {sample['metadatas'][0]}")
        else:
            print("❌ 'biblia' collection not found.")
            
    except Exception as e:
        print(f"❌ Error: {e}")

if __name__ == "__main__":
    diagnose()
