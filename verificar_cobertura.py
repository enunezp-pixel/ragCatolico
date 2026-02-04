import chromadb
client = chromadb.PersistentClient(path="/app/rag_biblia/chroma_db")
col = client.get_collection(name="biblia")
res = col.get(include=["metadatas"])
libros = set(m["libro"] for m in res["metadatas"])
print(f"Total Fragmentos: {len(res['ids'])}")
print(f"Total Libros: {len(libros)}")
print(f"Libros (primeros 10): {sorted(list(libros))[:10]}")