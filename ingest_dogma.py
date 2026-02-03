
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

class GeneradorEmbeddingsDogma:
    def __init__(self, modelo_nombre: str = 'paraphrase-multilingual-MiniLM-L12-v2'):
        """
        Initialize the embedding generator for Dogma (Catechism).
        """
        self.modelo_nombre = modelo_nombre
        print(f"Loading model: {modelo_nombre}...")
        self.modelo = SentenceTransformer(modelo_nombre)
        
    def cargar_datos(self, input_path: Path) -> List[Dict]:
        """
        Load Catechism JSON data.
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
                
            fragmentos.append({
                'id': f"CEC {numeral}",
                'numeral': numeral,
                'contenido': texto_limpio,
                'source': 'catecismo', # Metadata for RAG filtering
                'palabras': len(texto_limpio.split())
            })
            
        # Sort by numeral (assuming numeric keys)
        try:
            fragmentos.sort(key=lambda x: int(x['numeral']))
        except ValueError:
            pass # Keep original order if non-numeric
            
        print(f"Loaded {len(fragmentos)} fragments.")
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

    def crear_indice_faiss(self, embeddings: np.ndarray) -> Optional['faiss.Index']:
        """
        Create a FAISS index for fast similarity search.
        """
        if not FAISS_AVAILABLE:
            return None
            
        print("Creating FAISS index...")
        dimension = embeddings.shape[1]
        
        # Normalize for cosine similarity (Inner Product)
        embeddings_norm = embeddings.copy()
        faiss.normalize_L2(embeddings_norm)
        
        index = faiss.IndexFlatIP(dimension)
        index.add(embeddings_norm)
        
        print(f"Index created with {index.ntotal} vectors.")
        return index

    def guardar_resultados(self, output_dir: Path, fragmentos: List[Dict], embeddings: np.ndarray, index_faiss=None):
        """
        Save all results to disk.
        """
        output_dir = Path(output_dir)
        output_dir.mkdir(parents=True, exist_ok=True)
        
        # 1. Save embeddings as numpy
        np.save(output_dir / "embeddings.npy", embeddings)
        print(f"   ✅ embeddings.npy")
        
        # 2. Save metadata (lightweight)
        metadata = [{k: v for k, v in f.items() if k != 'contenido'} for f in fragmentos]
        with open(output_dir / "metadata.json", 'w', encoding='utf-8') as f:
            json.dump({
                'modelo': self.modelo_nombre,
                'fecha': datetime.now().isoformat(),
                'total': len(fragmentos),
                'fragmentos': metadata
            }, f, ensure_ascii=False, indent=2)
        print(f"   ✅ metadata.json")
        
        # 3. Save complete pickle (for easy loading)
        datos_completos = {
            'fragmentos': fragmentos,
            'embeddings': embeddings,
            'modelo': self.modelo_nombre,
            'source': 'catecismo'
        }
        with open(output_dir / "catecismo_embeddings.pkl", 'wb') as f:
            pickle.dump(datos_completos, f, protocol=pickle.HIGHEST_PROTOCOL)
        print(f"   ✅ catecismo_embeddings.pkl")
        
        # 4. Save FAISS index
        if index_faiss:
            faiss.write_index(index_faiss, str(output_dir / "faiss_index.bin"))
            print(f"   ✅ faiss_index.bin")

def main():
    parser = argparse.ArgumentParser(description='Generate embeddings for Catechism')
    parser.add_argument('--input', type=Path, default=Path('sources/dogma/catecismo/catecismo_completo.json'))
    parser.add_argument('--output-dir', type=Path, default=Path('rag_biblia/dogma_embeddings'))
    args = parser.parse_args()
    
    if not args.input.exists():
        print(f"❌ Error: Input file {args.input} not found.")
        return 1
        
    gen = GeneradorEmbeddingsDogma()
    fragmentos = gen.cargar_datos(args.input)
    embeddings = gen.generar_embeddings(fragmentos)
    index = gen.crear_indice_faiss(embeddings)
    gen.guardar_resultados(args.output_dir, fragmentos, embeddings, index)
    
    return 0

if __name__ == '__main__':
    exit(main())
