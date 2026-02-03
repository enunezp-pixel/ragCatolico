
import chromadb
from sentence_transformers import SentenceTransformer
from pathlib import Path

def test_retrieval(query):
    db_path = "/opt/ragBiblia/rag_biblia/chroma_db"
    client = chromadb.PersistentClient(path=db_path)
    collection = client.get_collection("biblia")
    
    model = SentenceTransformer('intfloat/multilingual-e5-small')
    query_input = f"query: {query}"
    query_emb = model.encode([query_input], convert_to_numpy=True)[0].tolist()
    
    print(f"\n--- Probando búsqueda para: '{query}' ---")
    
    # Búsqueda global (Todos)
    res_all = collection.query(query_embeddings=[query_emb], n_results=10)
    print("\n[TODOS] Top 10 resultados:")
    for i in range(len(res_all['ids'][0])):
        meta = res_all['metadatas'][0][i]
        print(f" - {res_all['ids'][0][i]} | Source: {meta.get('testamento')} | Libro: {meta.get('libro')} | Score: {1.0 - res_all['distances'][0][i]:.4f}")

    # Búsqueda filtrada (Canonico)
    res_can = collection.query(query_embeddings=[query_emb], n_results=5, where={"testamento": "Canonico"})
    print("\n[CANONICO] Top 5 resultados:")
    for i in range(len(res_can['ids'][0])):
        meta = res_can['metadatas'][0][i]
        print(f" - {res_can['ids'][0][i]} | Libro: {meta.get('libro')} | Score: {1.0 - res_can['distances'][0][i]:.4f}")

if __name__ == "__main__":
    query = "¿Qué es un impedimento dirimente?"
    test_retrieval(query)
