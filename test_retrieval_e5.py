import chromadb
from sentence_transformers import SentenceTransformer
import numpy as np
import os

# Set cache dir to the one in docker if running inside
os.environ['TRANSFORMERS_CACHE'] = '/root/.cache'

model = SentenceTransformer('intfloat/multilingual-e5-small')
client = chromadb.PersistentClient(path='rag_biblia/chroma_db')
col = client.get_collection('biblia')

query = '??Qu?? es la transubstanciaci??n?'
query_input = f'query: {query}'
print(f"Querying: {query_input}")

q_emb = model.encode([query_input])[0]

results = col.query(query_embeddings=[q_emb.tolist()], n_results=5)
print('\nRESULTS:')
for i in range(len(results['ids'][0])):
    meta = results['metadatas'][0][i]
    print(f"- [{meta['libro']} {meta['capitulo']}] {results['documents'][0][i][:100]}... (Dist: {results['distances'][0][i]:.4f})")
