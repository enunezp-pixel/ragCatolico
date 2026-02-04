import chromadb
import json

c = chromadb.PersistentClient(path='/app/rag_biblia/chroma_db')
col = c.get_collection('biblia')
r = col.get(where={'testamento': 'Enciclica'}, limit=3)
print(json.dumps(r['metadatas'], indent=2, ensure_ascii=False))
