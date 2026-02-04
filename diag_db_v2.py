import chromadb
import sys

db_path = 'rag_biblia/chroma_db'
print(f'Connecting to {db_path}...')
try:
    client = chromadb.PersistentClient(path=db_path)
    col = client.get_collection('biblia')
    total = col.count()
    print('Total Count: ' + str(total))
    
    dogma = col.get(where={'testamento': 'Dogma'})
    print('Dogma Count: ' + str(len(dogma['ids'])))
    
    if len(dogma['ids']) > 0:
        print('Sample Dogma: ' + str(dogma['ids'][0]))
    
except Exception as e:
    print('ERROR: ' + str(e))
    import traceback
    traceback.print_exc()
