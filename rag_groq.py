import os
import re
import json
import argparse
import numpy as np
import chromadb
from pathlib import Path
from typing import List, Dict, Optional
from sentence_transformers import SentenceTransformer, CrossEncoder
from groq import Groq
from system_prompts import get_prompt, list_prompts
import sys

# Force utf-8 stdout
sys.stdout.reconfigure(encoding='utf-8')

class RAGBibliaGroq:
    def __init__(
        self,
        embeddings_dir: Path,
        groq_api_key: str,
        modelo_groq: str = "llama-3.3-70b-versatile",
        system_prompt: str = "simple",
        use_reranker: bool = False  # CHANGED: Default to False to avoid memory issues
    ):
        self.embeddings_dir = Path(embeddings_dir)
        self.db_path = str(self.embeddings_dir.parent / "chroma_db")
        self.groq_client = Groq(api_key=groq_api_key)
        self.modelo_groq = modelo_groq
        self.system_prompt_type = system_prompt
        self.use_reranker = use_reranker
        
        # print(f"🚀 Iniciando RAG Biblia (E5 Model)...")
        # UPDATED MODEL TO E5
        self.modelo_emb_name = 'intfloat/multilingual-e5-small'
        self.modelo = SentenceTransformer(self.modelo_emb_name)
        
        self.chroma_client = chromadb.PersistentClient(path=self.db_path)
        self.collection = self.chroma_client.get_collection(name="biblia")
        
        # FIXED: Only load reranker if explicitly requested
        self.modelo_rerank = None
        if self.use_reranker:
            # print("📊 Cargando modelo de re-ranking...")
            self.modelo_rerank = CrossEncoder('cross-encoder/mmarco-mMiniLMv2-L12-H384-v1')
        
        # print("✅ Sistema listo\n")

    def buscar_fragmentos(self, query: str, top_k: int = 5, filtro_testamento: Optional[str] = None) -> List[Dict]:
        # E5 requires 'query: ' prefix
        query_input = f"query: {query}"
        query_embedding = self.modelo.encode([query_input], convert_to_numpy=True)[0]
        
        where_clause = {"testamento": filtro_testamento} if filtro_testamento else None
        results = self.collection.query(query_embeddings=[query_embedding.tolist()], n_results=top_k, where=where_clause)
        
        fragmentos = []
        if results['ids']:
            for i in range(len(results['ids'][0])):
                fragmentos.append({
                    'id': results['ids'][0][i],
                    'contenido': results['documents'][0][i],
                    'libro': results['metadatas'][0][i]['libro'],
                    'testamento': results['metadatas'][0][i]['testamento'],
                    'capitulo': results['metadatas'][0][i]['capitulo'],
                    'score': 1.0 - results['distances'][0][i]
                })
        return fragmentos

    def re_rank(self, query: str, fragmentos: List[Dict], top_n: int = 5) -> List[Dict]:
        if not fragmentos: return []
        
        # FIXED: Skip reranking if model not loaded
        if not self.modelo_rerank:
            # print("⚡ Modo rápido: sin re-ranking")
            return fragmentos[:top_n]
        
        # Increased pool for better Dogma recall
        pool_size = 30
        pool = fragmentos[:pool_size] 
        
        # print(f"🔄 Re-rankeando {len(pool)} fragmentos...")
        pares = [[query, f['contenido']] for f in pool]
        
        scores = self.modelo_rerank.predict(pares)
        for i, frag in enumerate(pool):
            frag['score_rerank'] = float(scores[i])
        return sorted(pool, key=lambda x: x['score_rerank'], reverse=True)[:top_n]

    def _preparar_mensajes(self, query: str, fragmentos: list, historial: list = None, usar_cot: bool = True, system_prompt_type: str = "simple"):
        contexto_biblico = "\n\n".join([f"--- FUENTE: {f['libro']} {f['capitulo']} ---\n{f['contenido']}" for f in fragmentos])
        system_prompt = get_prompt(system_prompt_type)
        system_prompt += "\n\n**REGLA**: Responde SOLO basado en el contexto."
        messages = [{"role": "system", "content": system_prompt}]
        if historial:
            for msg in historial: messages.append(msg)
        messages.append({"role": "user", "content": f"CONTEXTO:\n{contexto_biblico}\n\nPREGUNTA:\n{query}"})
        return messages

    def generar_respuesta(self, query: str, fragmentos: List[Dict], usar_cot: bool = True, stream: bool = False):
        messages = self._preparar_mensajes(query, fragmentos, usar_cot=usar_cot, system_prompt_type=self.system_prompt_type)
        try:
            completion = self.groq_client.chat.completions.create(
                messages=messages, model=self.modelo_groq, temperature=0.0, max_tokens=1000, stream=stream
            )
            if stream: return completion
            respuesta = completion.choices[0].message.content
            return {
                'respuesta': respuesta,
                'tokens_usados': completion.usage.total_tokens,
                'fuentes': [{'libro': f['libro'], 'capitulo': f['capitulo'], 'score': f.get('score_rerank', f.get('score', 0))} for f in fragmentos]
            }
        except Exception as e:
            return {'error': str(e), 'respuesta': f'Error: {e}'}

    def consultar(self, query: str, top_k: int = 3, filtro_testamento: Optional[str] = None):
        # Increased initial fetch to 60 to ensure recall
        if self.use_reranker:
            candidatos = self.buscar_fragmentos(query, 60, filtro_testamento)
            fragmentos = self.re_rank(query, candidatos, top_n=top_k)
        else:
            # Fast mode: direct retrieval without reranking
            fragmentos = self.buscar_fragmentos(query, top_k, filtro_testamento)
        return self.generar_respuesta(query, fragmentos)
    
if __name__ == "__main__":
    # Simple CLI Test
    api_key = os.environ.get("GROQ_API_KEY")
    if not api_key:
        print("Error: GROQ_API_KEY env var missing")
        print("Please export GROQ_API_KEY='your_key'")
        exit(1)
        
    parser = argparse.ArgumentParser()
    parser.add_argument("--query", type=str, required=True)
    parser.add_argument("--top_k", type=int, default=3)
    parser.add_argument("--testamento", type=str, default=None)
    parser.add_argument("--rerank", action="store_true", help="Enable reranking (slower, more accurate)")
    
    args = parser.parse_args()
    
    rag = RAGBibliaGroq(
        Path("rag_biblia/embeddings"), 
        api_key,
        use_reranker=args.rerank
    )
    result = rag.consultar(args.query, args.top_k, args.testamento)
    
    print("\n" + "="*40)
    print("RESPUESTA RAG:")
    print("="*40)
    print(result['respuesta'])
    print("\nFUENTES:")
    for f in result.get('fuentes', []):
        print(f" - {f['libro']} {f['capitulo']} (Score: {f['score']:.4f})")
