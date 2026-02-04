import os
import chromadb
from sentence_transformers import SentenceTransformer
import json
import sys
import traceback
import time

# Force utf-8 stdout
sys.stdout.reconfigure(encoding='utf-8')

# Configuración
CHROMA_PATH = "rag_biblia/chroma_db"
CATECISMO_JSON = "sources/catecismo/catecismo/catecismo_completo.json"
COMPENDIO_JSON = "sources/catecismo/compendio/compendio_completo.json"
MODEL_NAME = "intfloat/multilingual-e5-small"

def main():
    print("ROCKET Iniciando ingestion de Dogma con E5 (DEBUG BATCH 5)...", flush=True)
    
    try:
        # Cargar modelos y DB
        print(f"   Cargando modelo {MODEL_NAME}...", flush=True)
        modelo = SentenceTransformer(MODEL_NAME)
        
        print("   Conectando a DB...", flush=True)
        chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
        collection = chroma_client.get_collection(name="biblia")
        print(f"   DB conectada. Elementos actuales: {collection.count()}", flush=True)
        
        BATCH_SIZE = 5

        # 1. Procesar Catecismo
        if os.path.exists(CATECISMO_JSON):
            print("BOOK Procesando Catecismo...", flush=True)
            with open(CATECISMO_JSON, "r", encoding="utf-8") as f:
                catecismo = json.load(f)
            print(f"   JSON cargado. {len(catecismo)} entradas.", flush=True)
                
            ids = []
            documents = []
            metadatas = []
            
            for num, text in catecismo.items():
                content = f"passage: [Catecismo {num}] {text}"
                ids.append(f"CEC_{num}")
                documents.append(content)
                metadatas.append({
                    "libro": "Catecismo",
                    "capitulo": num,
                    "testamento": "Dogma"
                })
            
            print("   Iniciando loop de batches...", flush=True)
            for i in range(0, len(ids), BATCH_SIZE):
                batch_ids = ids[i:i+BATCH_SIZE]
                batch_docs = documents[i:i+BATCH_SIZE]
                batch_meta = metadatas[i:i+BATCH_SIZE]
                try:
                    print(f"   Encoding batch {i} (Tam: {len(batch_docs)})...", flush=True)
                    embeddings = modelo.encode(batch_docs).tolist()
                    print(f"   Upserting batch {i}...", flush=True)
                    collection.upsert(ids=batch_ids, documents=batch_docs, metadatas=batch_meta, embeddings=embeddings)
                    print(f"   Batch {i//BATCH_SIZE + 1} completado.", flush=True)
                except Exception as e:
                    print(f"   ERROR en batch {i}: {e}", flush=True)
                    traceback.print_exc()
                    break

        print("CHECK Dogma integrado con exito.", flush=True)

    except Exception as global_e:
        print(f"CRITICAL ERROR: {global_e}")
        traceback.print_exc()

if __name__ == "__main__":
    main()
