
import chromadb
import sys

def diagnose():
    db_path = "/opt/ragBiblia/rag_biblia/chroma_db"
    try:
        client = chromadb.PersistentClient(path=db_path)
        collection = client.get_collection("biblia")
        
        count = collection.count()
        print(f"Total documents in 'biblia' collection: {count}")
        
        # Try a specific query for Canonico
        print("Testing query for 'Canonico'...")
        results = collection.query(
            query_embeddings=[[0.1] * 384], # Dummy embedding of correct dimension (E5-small is 384)
            n_results=5,
            where={"testamento": "Canonico"}
        )
        print(f"Query successful. Found {len(results['ids'][0])} results.")
        
        # Check first 5 IDs
        print(f"First 5 IDs: {results['ids'][0]}")

    except Exception as e:
        print(f"ERROR: {e}")
        import traceback
        traceback.print_exc()

if __name__ == "__main__":
    diagnose()
