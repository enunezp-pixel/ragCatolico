#!/usr/bin/env python3
"""
Script para generar embeddings de los fragmentos bíblicos para RAG.
Usa sentence-transformers para crear embeddings semánticos.
"""

import json
import numpy as np
import pickle
from pathlib import Path
from typing import List, Dict, Optional
from datetime import datetime
import argparse
from tqdm import tqdm

# Verificar si FAISS está disponible
try:
    import faiss
    FAISS_AVAILABLE = True
except ImportError:
    FAISS_AVAILABLE = False
    print("⚠️  FAISS no está instalado. Se usará búsqueda simple sin índice vectorial.")
    print("   Para instalar: pip install faiss-cpu")

from sentence_transformers import SentenceTransformer


class GeneradorEmbeddingsBiblia:
    """Genera embeddings para fragmentos bíblicos"""
    
    def __init__(self, modelo_nombre: str = "paraphrase-multilingual-MiniLM-L12-v2"):
        """
        Inicializa el generador de embeddings.
        
        Args:
            modelo_nombre: Nombre del modelo de sentence-transformers
                          Recomendados para español:
                          - paraphrase-multilingual-MiniLM-L12-v2 (rápido, 384 dim)
                          - paraphrase-multilingual-mpnet-base-v2 (mejor calidad, 768 dim)
        """
        print(f"🤖 Cargando modelo: {modelo_nombre}")
        self.modelo = SentenceTransformer(modelo_nombre)
        self.dimension = self.modelo.get_sentence_embedding_dimension()
        print(f"   ✅ Modelo cargado. Dimensión embeddings: {self.dimension}")
    
    def cargar_fragmentos(self, json_path: Path) -> List[Dict]:
        """Carga los fragmentos desde el JSON"""
        print(f"\n📄 Cargando fragmentos desde {json_path}")
        with open(json_path, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        fragmentos = data['fragmentos']
        print(f"   ✅ {len(fragmentos)} fragmentos cargados")
        return fragmentos
    
    def generar_embeddings(
        self,
        fragmentos: List[Dict],
        batch_size: int = 32,
        show_progress: bool = True
    ) -> np.ndarray:
        """
        Genera embeddings para todos los fragmentos.
        
        Args:
            fragmentos: Lista de fragmentos con 'contenido'
            batch_size: Tamaño de lote para procesamiento
            show_progress: Mostrar barra de progreso
        
        Returns:
            Array numpy con embeddings (shape: [n_fragmentos, dimension])
        """
        print(f"\n🔄 Generando embeddings...")
        print(f"   • Total fragmentos: {len(fragmentos)}")
        print(f"   • Batch size: {batch_size}")
        print(f"   • Dimensión: {self.dimension}")
        
        # Extraer textos
        textos = [frag['contenido'] for frag in fragmentos]
        
        # Generar embeddings con barra de progreso
        embeddings = self.modelo.encode(
            textos,
            batch_size=batch_size,
            show_progress_bar=show_progress,
            convert_to_numpy=True
        )
        
        print(f"   ✅ Embeddings generados: shape {embeddings.shape}")
        return embeddings
    
    def crear_indice_faiss(
        self,
        embeddings: np.ndarray,
        use_gpu: bool = False
    ) -> Optional['faiss.Index']:
        """
        Crea un índice FAISS para búsqueda rápida.
        
        Args:
            embeddings: Array de embeddings
            use_gpu: Usar GPU si está disponible
        
        Returns:
            Índice FAISS o None si no está disponible
        """
        if not FAISS_AVAILABLE:
            return None
        
        print(f"\n🔍 Creando índice FAISS...")
        
        # Normalizar embeddings para usar cosine similarity
        embeddings_norm = embeddings.copy()
        faiss.normalize_L2(embeddings_norm)
        
        # Crear índice
        dimension = embeddings.shape[1]
        index = faiss.IndexFlatIP(dimension)  # Inner Product (cosine similarity)
        
        # Agregar vectores
        index.add(embeddings_norm)
        
        print(f"   ✅ Índice creado con {index.ntotal} vectores")
        return index
    
    def guardar_embeddings(
        self,
        output_dir: Path,
        fragmentos: List[Dict],
        embeddings: np.ndarray,
        index_faiss: Optional['faiss.Index'] = None,
        modelo_nombre: str = None
    ):
        """
        Guarda los embeddings y metadata en varios formatos.
        
        Args:
            output_dir: Directorio de salida
            fragmentos: Lista de fragmentos con metadata
            embeddings: Array de embeddings
            index_faiss: Índice FAISS (opcional)
            modelo_nombre: Nombre del modelo usado
        """
        output_dir.mkdir(parents=True, exist_ok=True)
        
        print(f"\n💾 Guardando embeddings en {output_dir}/")
        
        # 1. Guardar embeddings como numpy array
        embeddings_path = output_dir / "embeddings.npy"
        np.save(embeddings_path, embeddings)
        print(f"   ✅ {embeddings_path.name} ({embeddings.nbytes / 1024 / 1024:.1f} MB)")
        
        # 2. Guardar metadata de fragmentos (sin contenido para ahorrar espacio)
        metadata = []
        for frag in fragmentos:
            metadata.append({
                'id': frag['id'],
                'libro': frag['libro'],
                'testamento': frag['testamento'],
                'capitulo': frag['capitulo'],
                'fragmento_num': frag['fragmento_num'],
                'total_fragmentos': frag['total_fragmentos'],
                'palabras': frag['palabras']
            })
        
        metadata_path = output_dir / "metadata.json"
        with open(metadata_path, 'w', encoding='utf-8') as f:
            json.dump({
                'modelo': modelo_nombre,
                'dimension': int(embeddings.shape[1]),
                'total_fragmentos': len(fragmentos),
                'fecha_generacion': datetime.now().isoformat(),
                'fragmentos': metadata
            }, f, ensure_ascii=False, indent=2)
        print(f"   ✅ {metadata_path.name}")
        
        # 3. Guardar fragmentos completos con embeddings en pickle
        datos_completos = {
            'fragmentos': fragmentos,
            'embeddings': embeddings,
            'modelo': modelo_nombre,
            'dimension': embeddings.shape[1]
        }
        
        pickle_path = output_dir / "biblia_embeddings.pkl"
        with open(pickle_path, 'wb') as f:
            pickle.dump(datos_completos, f, protocol=pickle.HIGHEST_PROTOCOL)
        
        size_mb = pickle_path.stat().st_size / 1024 / 1024
        print(f"   ✅ {pickle_path.name} ({size_mb:.1f} MB)")
        
        # 4. Guardar índice FAISS si existe
        if index_faiss is not None and FAISS_AVAILABLE:
            faiss_path = output_dir / "faiss_index.bin"
            faiss.write_index(index_faiss, str(faiss_path))
            print(f"   ✅ {faiss_path.name}")
        
        # 5. Crear archivo de configuración
        config = {
            'modelo': modelo_nombre,
            'dimension': int(embeddings.shape[1]),
            'total_fragmentos': len(fragmentos),
            'fecha_generacion': datetime.now().isoformat(),
            'archivos': {
                'embeddings': 'embeddings.npy',
                'metadata': 'metadata.json',
                'pickle': 'biblia_embeddings.pkl',
                'faiss': 'faiss_index.bin' if index_faiss else None
            }
        }
        
        config_path = output_dir / "config.json"
        with open(config_path, 'w', encoding='utf-8') as f:
            json.dump(config, f, ensure_ascii=False, indent=2)
        print(f"   ✅ {config_path.name}")
    
    def buscar_similares(
        self,
        query: str,
        fragmentos: List[Dict],
        embeddings: np.ndarray,
        index_faiss: Optional['faiss.Index'] = None,
        top_k: int = 5
    ) -> List[Dict]:
        """
        Busca fragmentos similares a una consulta.
        
        Args:
            query: Texto de consulta
            fragmentos: Lista de fragmentos
            embeddings: Array de embeddings
            index_faiss: Índice FAISS (si está disponible)
            top_k: Número de resultados a retornar
        
        Returns:
            Lista de fragmentos similares con scores
        """
        # Generar embedding de la consulta
        query_embedding = self.modelo.encode([query], convert_to_numpy=True)[0]
        
        if index_faiss is not None and FAISS_AVAILABLE:
            # Búsqueda rápida con FAISS
            query_norm = query_embedding.copy().reshape(1, -1)
            faiss.normalize_L2(query_norm)
            
            scores, indices = index_faiss.search(query_norm, top_k)
            
            resultados = []
            for idx, score in zip(indices[0], scores[0]):
                frag = fragmentos[idx].copy()
                frag['score'] = float(score)
                resultados.append(frag)
        else:
            # Búsqueda simple con numpy
            # Calcular cosine similarity
            embeddings_norm = embeddings / np.linalg.norm(embeddings, axis=1, keepdims=True)
            query_norm = query_embedding / np.linalg.norm(query_embedding)
            
            similarities = embeddings_norm @ query_norm
            top_indices = np.argsort(similarities)[-top_k:][::-1]
            
            resultados = []
            for idx in top_indices:
                frag = fragmentos[int(idx)].copy()
                frag['score'] = float(similarities[idx])
                resultados.append(frag)
        
        return resultados


def main():
    parser = argparse.ArgumentParser(
        description='Genera embeddings para los fragmentos bíblicos'
    )
    parser.add_argument(
        '--input',
        type=Path,
        default=Path('rag_biblia/biblia_fragmentos.json'),
        help='Archivo JSON con fragmentos'
    )
    parser.add_argument(
        '--output-dir',
        type=Path,
        default=Path('rag_biblia/embeddings'),
        help='Directorio de salida para embeddings'
    )
    parser.add_argument(
        '--modelo',
        type=str,
        default='paraphrase-multilingual-MiniLM-L12-v2',
        help='Modelo de sentence-transformers'
    )
    parser.add_argument(
        '--batch-size',
        type=int,
        default=32,
        help='Tamaño de lote para procesamiento'
    )
    parser.add_argument(
        '--crear-indice',
        action='store_true',
        help='Crear índice FAISS para búsqueda rápida'
    )
    parser.add_argument(
        '--test-busqueda',
        action='store_true',
        help='Probar búsqueda con consultas de ejemplo'
    )
    
    args = parser.parse_args()
    
    # Verificar que existe el archivo de entrada
    if not args.input.exists():
        print(f"❌ Error: No existe el archivo {args.input}")
        return 1
    
    print("="*80)
    print("GENERACIÓN DE EMBEDDINGS - BIBLIA RAG")
    print("="*80)
    
    # 1. Inicializar generador
    generador = GeneradorEmbeddingsBiblia(modelo_nombre=args.modelo)
    
    # 2. Cargar fragmentos
    fragmentos = generador.cargar_fragmentos(args.input)
    
    # 3. Generar embeddings
    embeddings = generador.generar_embeddings(
        fragmentos,
        batch_size=args.batch_size,
        show_progress=True
    )
    
    # 4. Crear índice FAISS si se solicita
    index_faiss = None
    if args.crear_indice:
        index_faiss = generador.crear_indice_faiss(embeddings)
    
    # 5. Guardar embeddings
    generador.guardar_embeddings(
        output_dir=args.output_dir,
        fragmentos=fragmentos,
        embeddings=embeddings,
        index_faiss=index_faiss,
        modelo_nombre=args.modelo
    )
    
    # 6. Test de búsqueda si se solicita
    if args.test_busqueda:
        print("\n" + "="*80)
        print("PRUEBA DE BÚSQUEDA SEMÁNTICA")
        print("="*80)
        
        queries_test = [
            "¿Cómo creó Dios el mundo?",
            "¿Qué dice Jesús sobre el amor?",
            "Historia de Moisés y el éxodo"
        ]
        
        for query in queries_test:
            print(f"\n🔍 Consulta: '{query}'")
            print("-" * 80)
            
            resultados = generador.buscar_similares(
                query,
                fragmentos,
                embeddings,
                index_faiss,
                top_k=3
            )
            
            for i, res in enumerate(resultados, 1):
                print(f"\n{i}. {res['libro']} - Cap. {res['capitulo']} (Score: {res['score']:.4f})")
                print(f"   {res['contenido'][:200]}...")
    
    print("\n" + "="*80)
    print("✅ EMBEDDINGS GENERADOS EXITOSAMENTE")
    print("="*80)
    print(f"\nArchivos en: {args.output_dir}/")
    print("  • embeddings.npy - Array numpy de embeddings")
    print("  • metadata.json - Metadata de fragmentos")
    print("  • biblia_embeddings.pkl - Datos completos (pickle)")
    if index_faiss:
        print("  • faiss_index.bin - Índice FAISS para búsqueda rápida")
    print("  • config.json - Configuración del modelo")
    
    return 0


if __name__ == '__main__':
    exit(main())
