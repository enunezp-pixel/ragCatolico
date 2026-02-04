import chromadb

client = chromadb.PersistentClient(path="/app/rag_biblia/chroma_db")
col = client.get_collection("biblia")
count = col.count()
print(f"Total items en ChromaDB: {count}")

# Get a sample to verify data integrity
sample = col.peek(limit=3)
print(f"\nSample de datos:")
for i, doc in enumerate(sample['documents']):
    meta = sample['metadatas'][i]
    print(f"\n{i+1}. {meta.get('libro', 'N/A')} {meta.get('capitulo', 'N/A')}")
    print(f"   Contenido: {doc[:100]}...")
