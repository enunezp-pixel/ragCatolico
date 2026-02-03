
import json
import pickle
import numpy as np
import argparse
from pathlib import Path
from datetime import datetime
from typing import List, Dict, Optional, Union
from sentence_transformers import SentenceTransformer

# Try to import faiss for fast search
try:
    import faiss
    FAISS_AVAILABLE = True
except ImportError:
    print("⚠️ FAISS not available. Using numpy for search (slower).")
    FAISS_AVAILABLE = False

class GeneradorEmbeddingsCanonico:
    def __init__(self, modelo_nombre: str = 'intfloat/multilingual-e5-small'):
        """
        Initialize the embedding generator for Canon Law.
        """
        self.modelo_nombre = modelo_nombre
        print(f"Loading model: {modelo_nombre}...")
        self.modelo = SentenceTransformer(modelo_nombre)
        
    def cargar_datos(self, input_path: Path) -> List[Dict]:
        """
        Load Canon Law JSON data.
        Expected format: {"1": "Text...", "2": "Text..."}
        """
        print(f"Loading data from {input_path}...")
        with open(input_path, 'r', encoding='utf-8') as f:
            raw_data = json.load(f)
            
        fragmentos = []
        # Convert dictionary to list of fragments
        for numeral, texto in raw_data.items():
            # Clean text
            texto_limpio = texto.strip()
            if not texto_limpio:
                continue
                
            # MAPPING STRATEGY:
            # Libro -> "Código de Derecho Canónico"
            # Capitulo -> Numeral (Canon Number)
            # Testamento -> "Canonico"
            
            fragmentos.append({
                'id': f"CIC {numeral}",
                'numeral': numeral,
                'contenido': f"passage: [Canon {numeral}] {texto_limpio}", # E5 format
                'source': 'canonico', 
                'libro': 'Código de Derecho Canónico',
                'capitulo': numeral, 
                'testamento': 'Canonico',
                'palabras': len(texto_limpio.split())
            })
            
        # Sort by numeral
        try:
            fragmentos.sort(key=lambda x: int(x['numeral']))
        except ValueError:
            pass 
            
        print(f"Loaded {len(fragmentos)} canons.")
        return fragmentos

    def generar_embeddings(self, fragmentos: List[Dict], batch_size: int = 32, show_progress: bool = True) -> np.ndarray:
        """
        Generate embeddings for the fragments.
        """
        textos = [f['contenido'] for f in fragmentos]
        print(f"Generating embeddings for {len(textos)} fragments...")
        
        embeddings = self.modelo.encode(
            textos, 
            batch_size=batch_size, 
            show_progress_bar=show_progress, 
            convert_to_numpy=True
        )
        
        return embeddings

    def guardar_resultados(self, output_dir: Path, fragmentos: List[Dict], embeddings: np.ndarray):
        """
        Save results to disk.
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # 1. Save embeddings
        np.save(output_dir / "embeddings.npy", embeddings)
        print(f"   ✅ embeddings.npy")
        
        # 2. Save metadata 
        metadata = [{k: v for k, v in f.items() if k != 'contenido'} for f in fragmentos]
        with open(output_dir / "metadata.json", 'w', encoding='utf-8') as f:
            json.dump({
                'modelo': self.modelo_nombre,
                'fecha': datetime.now().isoformat(),
                'total': len(fragmentos),
                'fragmentos': metadata
            }, f, ensure_ascii=False, indent=2)
        print(f"   ✅ metadata.json")
        
        # 3. Save pickle
        datos_completos = {
            'fragmentos': fragmentos,
            'embeddings': embeddings,
            'modelo': self.modelo_nombre,
            'source': 'canonico'
        }
        with open(output_dir / "canonico_embeddings.pkl", 'wb') as f:
            pickle.dump(datos_completos, f, protocol=pickle.HIGHEST_PROTOCOL)
        print(f"   ✅ canonico_embeddings.pkl")

def main():
    parser = argparse.ArgumentParser(description='Generate embeddings for Canon Law')
    parser.add_argument('--input', type=Path, default=Path('sources/dogma/canonico/codigo_canonico.json'))
    parser.add_argument('--output-dir', type=Path, default=Path('rag_biblia/canonico_embeddings'))
    args = parser.parse_args()
    
    if not args.input.exists():
        print(f"❌ Error: Input file {args.input} not found.")
        return 1
        
    gen = GeneradorEmbeddingsCanonico()
    fragmentos = gen.cargar_datos(args.input)
    embeddings = gen.generar_embeddings(fragmentos)
    gen.guardar_resultados(args.output_dir, fragmentos, embeddings)
    
    # Also update ChromaDB directly?
    # Ideally yes, but let's stick to the file generation first to match the pattern,
    # or create a separate upsert script.
    # Given the previous existing `ingest_catecismo.py` did UPSERT, let's add that here too.
    
    print("\n🚀 Upserting to ChromaDB...")
    try:
        import chromadb
        # Use absolute path to avoid ambiguity
        db_path = "/opt/ragBiblia/rag_biblia/chroma_db"
        client = chromadb.PersistentClient(path=db_path)
        # Use get_or_create_collection to be more robust
        collection = client.get_or_create_collection("biblia")
        
        ids = [f['id'] for f in fragmentos]
        docs = [f['contenido'] for f in fragmentos]
        metas = [{
            'libro': f['libro'],
            'capitulo': f['capitulo'],
            'testamento': f['testamento'],
            'source': f['source']
        } for f in fragmentos]
        
        # Batch upsert
        batch_size = 100
        for i in range(0, len(ids), batch_size):
            collection.upsert(
                ids=ids[i:i+batch_size],
                documents=docs[i:i+batch_size],
                metadatas=metas[i:i+batch_size],
                embeddings=embeddings[i:i+batch_size].tolist()
            )
        print(f"✅ Upserted {len(ids)} canons to ChromaDB.")
        
    except Exception as e:
        print(f"⚠️ Error upserting to ChromaDB: {e}")

    return 0

if __name__ == '__main__':
    exit(main())
