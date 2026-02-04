import chromadb
import sys
from collections import Counter

db_path = "/app/rag_biblia/chroma_db"
print(f"Connecting to DB at {db_path}...")

try:
    client = chromadb.PersistentClient(path=db_path)
    cols = client.list_collections()
    print(f"Collections found: {[c.name for c in cols]}")
    
    for c in cols:
        print(f"\n--- Collection: {c.name} ---")
        count = c.count()
        print(f"Total Count: {count}")
        
        if count == 0:
            continue
            
        # Get a sample to see metadata structure
        peek = c.get(limit=10)
        if peek['metadatas']:
            print("Sample Metadatas:")
            for m in peek['metadatas']:
                print(m)
                
            # Check unique values for 'testamento' and 'libro'
            # We can't fetch all easily if it's huge, but 6000 is small.
            all_items = c.get()
            if all_items['metadatas']:
                testamentos = [m.get('testamento', 'N/A') for m in all_items['metadatas']]
                libros = [m.get('libro', 'N/A') for m in all_items['metadatas']]
                
                print("\nDistribution by Testamento:")
                print(Counter(testamentos))
                
                print("\nTop 20 Libros:")
                print(Counter(libros).most_common(20))
                
                # Search specifically for "Catecismo" in any field
                catecismo_hits = [m for m in all_items['metadatas'] if 'Catecismo' in str(m)]
                print(f"\nEntries containing 'Catecismo' in metadata: {len(catecismo_hits)}")
                if catecismo_hits:
                    print(f"Sample Catecismo hit: {catecismo_hits[0]}")

except Exception as e:
    print(f"CRITICAL ERROR: {e}")
