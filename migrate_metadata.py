import chromadb
import logging

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("MigrateDB")

CHROMA_PATH = "/app/rag_biblia/chroma_db"

def main():
    print(f"Connecting to DB at {CHROMA_PATH}...")
    client = chromadb.PersistentClient(path=CHROMA_PATH)
    collection = client.get_collection("biblia")
    
    # Buscar todos los items con testamento='Dogma'
    print("Buscando items con testamento='Dogma'...")
    results = collection.get(where={"testamento": "Dogma"})
    
    ids = results['ids']
    metadatas = results['metadatas']
    
    if not ids:
        print("No se encontraron items para migrar.")
        return

    print(f"Encontrados {len(ids)} items. Migrando a 'Catecismo'...")
    
    new_metadatas = []
    for m in metadatas:
        m['testamento'] = 'Catecismo' # Cambiar valor
        new_metadatas.append(m)
        
    # Actualizar en lotes de 500 para seguridad
    batch_size = 500
    for i in range(0, len(ids), batch_size):
        end = min(i + batch_size, len(ids))
        batch_ids = ids[i:end]
        batch_metas = new_metadatas[i:end]
        
        collection.update(ids=batch_ids, metadatas=batch_metas)
        print(f"   Actualizados {end}/{len(ids)}...")
        
    print("✅ Migración completada. Todos los items 'Dogma' son ahora 'Catecismo'.")

if __name__ == "__main__":
    main()