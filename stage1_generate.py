import os
import json
import sys
from sentence_transformers import SentenceTransformer
import pickle

# Force utf-8 stdout
sys.stdout.reconfigure(encoding='utf-8')

# Configuración
CATECISMO_JSON = "sources/catecismo/catecismo/catecismo_completo.json"
COMPENDIO_JSON = "sources/catecismo/compendio/compendio_completo.json"
MODEL_NAME = "intfloat/multilingual-e5-small"
OUTPUT_FILE = "catecismo_embeddings.pkl"

def main():
    print("ROCKET [STAGE 1] Generating Embeddings to File...", flush=True)
    
    # Load Model ONLY
    print(f"   Loading model {MODEL_NAME}...", flush=True)
    modelo = SentenceTransformer(MODEL_NAME)
    
    all_data = []

    # 1. Process Catecismo
    if os.path.exists(CATECISMO_JSON):
        print("BOOK Processing Catecismo...", flush=True)
        with open(CATECISMO_JSON, "r", encoding="utf-8") as f:
            catecismo = json.load(f)
            
        for num, text in catecismo.items():
            content = f"passage: [Catecismo {num}] {text}"
            all_data.append({
                "id": f"CEC_{num}",
                "document": content,
                "metadata": {
                    "libro": "Catecismo",
                    "capitulo": num,
                    "testamento": "Dogma"
                }
            })

    # 2. Process Compendio
    if os.path.exists(COMPENDIO_JSON):
        print("BOOK Processing Compendio...", flush=True)
        with open(COMPENDIO_JSON, "r", encoding="utf-8") as f:
            compendio = json.load(f)
            
        for num, text in compendio.items():
            content = f"passage: [Compendio {num}] {text}"
            all_data.append({
                "id": f"COMP_{num}",
                "document": content,
                "metadata": {
                    "libro": "Compendio",
                    "capitulo": num,
                    "testamento": "Dogma"
                }
            })
            
    print(f"   Total items to encode: {len(all_data)}", flush=True)
    
    # Generate Embeddings
    documents = [d['document'] for d in all_data]
    print("   Encoding all documents...", flush=True)
    embeddings = modelo.encode(documents, show_progress_bar=True)
    
    # Save to file
    output_data = {
        "data": all_data,
        "embeddings": embeddings
    }
    
    print(f"   Saving to {OUTPUT_FILE}...", flush=True)
    with open(OUTPUT_FILE, "wb") as f:
        pickle.dump(output_data, f)
        
    print("CHECK [STAGE 1] Complete.", flush=True)

if __name__ == "__main__":
    main()
