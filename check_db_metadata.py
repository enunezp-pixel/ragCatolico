
import chromadb
from pathlib import Path

def main():
    db_path = "/opt/ragBiblia/rag_biblia/chroma_db"
    client = chromadb.PersistentClient(path=db_path)
    collection = client.get_collection("biblia")
    
    results = collection.get(limit=100)
    metadatas = results['metadatas']
    
    unique_testamentos = set()
    for meta in metadatas:
        unique_testamentos.add(meta.get('testamento', 'N/A'))
        
    print(f"Unique 'testamento' values in first 100 results: {unique_testamentos}")
    
    # Try specifically for Catecismo
    res_cat = collection.get(where={"libro": "Catecismo"}, limit=1)
    if res_cat['metadatas']:
        print(f"Catecismo metadata sample: {res_cat['metadatas'][0]}")

if __name__ == "__main__":
    main()
