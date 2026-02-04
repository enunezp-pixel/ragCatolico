import chromadb
import sys

db_path = "/app/rag_biblia/chroma_db"
target_id = "CEC_1376"

print(f"Inspecting ID: {target_id}")

client = chromadb.PersistentClient(path=db_path)
collection = client.get_collection("biblia")

result = collection.get(ids=[target_id])

if result['ids']:
    print("\n--- Metadata ---")
    print(result['metadatas'][0])
    print("\n--- Document Content ---")
    print(result['documents'][0])
else:
    print(f"\nID {target_id} NOT FOUND.")
    
    # Try to find nearby IDs
    print("\nSearching for nearby IDs...")
    nearby = collection.get(limit=10, where={"libro": "Catecismo"})
    # This just gets first 10. Not useful for "nearby".
    # We rely on the specific ID.
