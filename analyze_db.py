import chromadb
import sys

CHROMA_PATH = "rag_biblia/chroma_db"

def main():
    print(f"Connecting to {CHROMA_PATH}...")
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    col = client.get_collection("biblia")
    
    print(f"Total count: {col.count()}")
    
    # Sample some items to see metadata
    results = col.get(limit=10, include=["metadatas"])
    print("Sample Metadatas:")
    for m in results["metadatas"]:
        print(m)
        
    # Count by 'testamento' or 'libro' if possible
    # Chroma doesn't have a direct 'group by', so we fetch all metadatas (might be too many for memory)
    # Instead, let's just check for specific known keys
    
    print("\nChecking for Catechism...")
    cate_results = col.get(where={"libro": "Catecismo"}, include=[])
    print(f"Catecismo items: {len(cate_results['ids'])}")
    
    print("Checking for Bible items...")
    bible_results = col.get(where={"testamento": {"$in": ["Antiguo", "Nuevo"]}}, include=[])
    print(f"Bible items: {len(bible_results['ids'])}")

if __name__ == "__main__":
    main()
