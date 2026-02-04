import streamlit as st
import os
import re
import json
import chromadb
import logging
import time
import numpy as np
from pathlib import Path
from typing import List, Dict, Optional, Tuple
from sentence_transformers import SentenceTransformer, CrossEncoder
from groq import Groq
from system_prompts import get_prompt

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("BibliaRAG")

# Mapeo de encíclicas a sus URLs en el Vaticano
ENCICLICA_URLS = {
    "Laudato si'": "https://www.vatican.va/content/francesco/es/encyclicals/documents/papa-francesco_20150524_enciclica-laudato-si.html",
    "Fratelli tutti": "https://www.vatican.va/content/francesco/es/encyclicals/documents/papa-francesco_20201003_enciclica-fratelli-tutti.html",
    "Dilexit nos": "https://www.vatican.va/content/francesco/es/encyclicals/documents/20241024-dilexit-nos.html",
    "Lumen fidei": "https://www.vatican.va/content/francesco/es/encyclicals/documents/papa-francesco_20130629_enciclica-lumen-fidei.html",
    "Fides et Ratio": "https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_14091998_fides-et-ratio.html",
    "Veritatis Splendor": "https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_06081993_veritatis-splendor.html",
    "Evangelium Vitae": "https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_25031995_evangelium-vitae.html",
    "Redemptoris Missio": "https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_07121990_redemptoris-missio.html",
    "Centesimus Annus": "https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_01051991_centesimus-annus.html",
    "Sollicitudo Rei Socialis": "https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_30121987_sollicitudo-rei-socialis.html",
    "Laborem Exercens": "https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_14091981_laborem-exercens.html",
    "Redemptor Hominis": "https://www.vatican.va/content/john-paul-ii/es/encyclicals/documents/hf_jp-ii_enc_04031979_redemptor-hominis.html",
    "Rerum Novarum": "https://www.vatican.va/content/leo-xiii/es/encyclicals/documents/hf_l-xiii_enc_15051891_rerum-novarum.html",
    "Deus Caritas Est": "https://www.vatican.va/content/benedict-xvi/es/encyclicals/documents/hf_ben-xvi_enc_20051225_deus-caritas-est.html",
    "Spe Salvi": "https://www.vatican.va/content/benedict-xvi/es/encyclicals/documents/hf_ben-xvi_enc_20071130_spe-salvi.html",
    "Caritas in Veritate": "https://www.vatican.va/content/benedict-xvi/es/encyclicals/documents/hf_ben-xvi_enc_20090629_caritas-in-veritate.html",
}

def get_enciclica_url(nombre_enciclica: str) -> Optional[str]:
    """Obtiene la URL de una encíclica en el sitio del Vaticano."""
    # Normalizar el nombre para la búsqueda
    nombre_normalizado = nombre_enciclica.strip()
    return ENCICLICA_URLS.get(nombre_normalizado)

def enrich_text_with_tooltips(text: str, fragments: list) -> str:
    """Enriquece el texto añadiendo tooltips HTML a las referencias citadas."""
    enriched_text = text
    sorted_frags = sorted(fragments, key=lambda x: len(f"{x['libro']} {x['capitulo']}"), reverse=True)
    
    for frag in sorted_frags:
        ref_str = f"{frag['libro']} {frag['capitulo']}"
        content_preview = frag['contenido'].replace('"', "'").replace('\n', ' ')[:400]
        
        # Determinar si es una encíclica y generar el enlace apropiado
        is_enciclica = frag.get('testamento') == 'Enciclica' or frag.get('source') == 'enciclica'
        
        if is_enciclica:
            url = get_enciclica_url(frag['libro'])
            if url:
                html = f'<a href="{url}" target="_blank" style="background-color: #fff3e0; color: #e65100; border-bottom: 2px dotted #ff6f00; cursor: pointer; font-weight: 500; padding: 0 4px; border-radius: 4px; text-decoration: none;" title="{content_preview} ...">{ref_str}</a>'
            else:
                html = f'<span style="background-color: #fff3e0; color: #e65100; border-bottom: 2px dotted #ff6f00; cursor: help; font-weight: 500; padding: 0 4px; border-radius: 4px;" title="{content_preview} ...">{ref_str}</span>'
        else:
            html = f'<span style="background-color: #e8f5e9; color: #1b5e20; border-bottom: 2px dotted #2e7d32; cursor: help; font-weight: 500; padding: 0 4px; border-radius: 4px;" title="{content_preview} ...">{ref_str}</span>'
        
        pattern = re.compile(re.escape(ref_str), re.IGNORECASE)
        enriched_text = pattern.sub(html, enriched_text)
        
    return enriched_text

class RAGBibliaWeb:
    def __init__(self, embeddings_dir: Path, groq_api_key: str):
        self.embeddings_dir = Path(embeddings_dir)
        self.db_path = str(self.embeddings_dir.parent / "chroma_db")
        self.groq_api_key = groq_api_key
        self._sistema_cache = {}  # Cache for different configurations
        
    @st.cache_resource
    def _cargar_sistema(_self, with_reranker: bool = False):  # FIXED: Default False to prevent crashes
        cache_key = f"reranker_{with_reranker}"
        logger.info(f"🔧 Cargando sistemas (Reranker={with_reranker})...")
        
        # UPDATED TO E5
        modelo_embeddings = SentenceTransformer('intfloat/multilingual-e5-small')
        logger.info("✅ Modelo de embeddings cargado")
        
        # FIXED: Only load reranker if explicitly requested to avoid memory issues
        modelo_rerank = None
        if with_reranker:
            logger.info("📊 Cargando modelo de re-ranking (esto puede tardar)...")
            try:
                modelo_rerank = CrossEncoder('cross-encoder/mmarco-mMiniLMv2-L12-H384-v1')
                logger.info("✅ Re-ranker cargado")
            except Exception as e:
                logger.error(f"❌ Error cargando re-ranker: {e}")
                logger.info("⚡ Continuando sin re-ranking")
        else:
            logger.info("⚡ Modo rápido: sin re-ranking")
            
        chroma_client = chromadb.PersistentClient(path=_self.db_path)
        collection = chroma_client.get_collection(name="biblia")
        groq_client = Groq(api_key=_self.groq_api_key)
        
        logger.info("✅ Sistema completamente cargado")
        return {
            'modelo_embeddings': modelo_embeddings,
            'modelo_rerank': modelo_rerank,
            'collection': collection,
            'groq_client': groq_client
        }

    def buscar_fragmentos(self, query: str, top_k: int = 50, filtro_testamento: str = None):
        logger.info(f"🔍 Búsqueda: '{query}' (top_k={top_k}, filtro={filtro_testamento})")
        sistema = self._cargar_sistema(with_reranker=st.session_state.get('use_reranker', True))
        # E5 requires 'query: ' prefix
        query_input = f"query: {query}"
        logger.info(f"   Generando embedding...")
        query_embedding = sistema['modelo_embeddings'].encode([query_input], convert_to_numpy=True)[0]
        logger.info(f"   Embedding generado. Consultando ChromaDB...")
        where_clause = {"testamento": filtro_testamento} if (filtro_testamento and filtro_testamento != "Todos") else None
        results = sistema['collection'].query(query_embeddings=[query_embedding.tolist()], n_results=top_k, where=where_clause)
        logger.info(f"   ChromaDB devolvió {len(results['ids'][0]) if results['ids'] else 0} resultados.")
        
        fragmentos = []
        for i in range(len(results['ids'][0])):
            fragmentos.append({
                'id': results['ids'][0][i], 'contenido': results['documents'][0][i],
                'libro': results['metadatas'][0][i]['libro'], 'testamento': results['metadatas'][0][i]['testamento'],
                'capitulo': results['metadatas'][0][i]['capitulo'], 'score': 1.0 - results['distances'][0][i],
                'source': results['metadatas'][0][i].get('source', '')
            })
        return fragmentos

    def re_rank(self, query: str, fragmentos: list, top_n: int = 6):
        if not fragmentos: return []
        sistema = self._cargar_sistema(with_reranker=True)
        if not sistema['modelo_rerank']: return fragmentos[:top_n]
        
        # Increased pool for better Dogma recall
        pool_size = 30
        pool = fragmentos[:pool_size] 
        logger.info(f"Re-rankeando {len(pool)} fragmentos...")
        pares = [[query, f['contenido']] for f in pool]
        scores = sistema['modelo_rerank'].predict(pares)
        
        for i, frag in enumerate(pool):
            raw = float(scores[i])
            normalized = 1 / (1 + np.exp(-raw)) 
            frag['score_rerank'] = normalized
            
        return sorted(pool, key=lambda x: x['score_rerank'], reverse=True)[:6]

    def generar_respuesta_stream(self, query: str, fragmentos: list, historial: list = None, modelo: str = "llama-3.3-70b-versatile", usar_cot: bool = True, system_prompt_type: str = "simple"):
        sistema = self._cargar_sistema(with_reranker=st.session_state.get('use_reranker', True))
        contexto_biblico = "\n\n".join([f"--- FUENTE: {f['libro']} {f['capitulo']} ---\n{f['contenido']}" for f in fragmentos])
        system_prompt = get_prompt(system_prompt_type)
        system_prompt += "\n\n**REGLA**: Responde SOLO basado en el contexto proporcionado."
        
        messages = [{"role": "system", "content": system_prompt}]
        if historial:
            for msg in historial[-6:]:
                if msg["role"] in ["user", "assistant"]: messages.append({"role": msg["role"], "content": msg["content"]})
        messages.append({"role": "user", "content": f"CONTEXTO RELEVANTE:\n{contexto_biblico}\n\nPREGUNTA ACTUAL:\n{query}"})
        
        try:
            return sistema['groq_client'].chat.completions.create(messages=messages, model=modelo, temperature=0.0, stream=True, stream_options={"include_usage": True}), None
        except:
            return sistema['groq_client'].chat.completions.create(messages=messages, model=modelo, temperature=0.0, stream=True), None

def main():
    st.set_page_config(page_title="Asistente RAG de la Biblia y el Catecismo", page_icon="🇻🇦", layout="wide")
    
    # Configurar idioma español en el HTML para evitar popup de traducción
    st.markdown("""
        <meta http-equiv="content-language" content="es">
        <style>
            html { lang: es; }
        </style>
    """, unsafe_allow_html=True)
    
    # Forzar el atributo lang en el elemento raíz
    st.components.v1.html("""
        <script>
            // Ejecutar inmediatamente al cargar
            (function() {
                document.documentElement.setAttribute('lang', 'es');
                document.documentElement.setAttribute('xml:lang', 'es');
            })();
        </script>
    """, height=0)
    
    st.title("🇻🇦 Asistente RAG de la Biblia y el Catecismo")
    
    if 'groq_api_key' not in st.session_state:
        st.session_state.groq_api_key = os.environ.get("GROQ_API_KEY", "")
        
    with st.sidebar:
        
        st.subheader("🚀 Velocidad")
        turbo_mode = st.toggle("Modo Turbo (Recomendado)", value=True, help="Desactiva el re-ranking para respuestas más rápidas")
        st.session_state.use_reranker = not turbo_mode
        if not turbo_mode:
            st.warning("⚠️ Re-ranking desactivado puede causar problemas de memoria en Raspberry Pi")
        top_k_final = st.slider("Resultados finales", 1, 10, 6)
        filtro_test = st.selectbox("Fuente", ["Todos", "Antiguo Testamento", "Nuevo Testamento", "Catecismo", "Derecho Canónico", "Encíclicas"])
        estilo = st.selectbox("Estilo de Respuesta", ["simple", "exegetico", "devocional", "historico", "teologico"])
        st.divider()
        if st.button("🗑️ Limpiar historial"):
            st.session_state.messages = []
            st.rerun()

    if "messages" not in st.session_state: st.session_state.messages = []
    
    if len(st.session_state.messages) == 0:
        with st.expander("ℹ️ Instrucciones y Guía de Uso", expanded=True):
            st.markdown("""
            ### 👋 ¡Bienvenido al Asistente RAG!
            Explora las Sagradas Escrituras y el Magisterio de la Iglesia con precisión tecnológica.
            
            #### 🛠️ Guía de Controles (Barra Lateral):
            * **📚 Fuente**: Elige dónde buscar: *Biblia* (AT/NT), *Catecismo*, *Encíclicas* o *Todos*.
            * **🎚️ Resultados Finales**: Cantidad de textos que analiza la IA.
              * *1-3*: Rápido y focalizado.
              * *6-10*: Más profundidad y contexto. (Recomendado: **6**)
            * **🎭 Estilo de Respuesta**: Define la personalidad del asistente:
              * **Simple**: Respuestas directas y concisas.
              * **Exegético**: Análisis académico detallado.
              * **Devocional**: Reflexión espiritual y aplicación.
              * **Histórico**: Contexto cultural y arqueológico.
              * **Teológico**: Síntesis doctrinal sistemática.
            
            #### 🚀 Cómo empezar:
            1. Configura los filtros de la izquierda a tu gusto.
            2. ¡Pregunta! Las citas son **interactivas** (clic para ver en el Vaticano).
            """)
    
    if not st.session_state.groq_api_key:
        st.warning("⚠️ Introduce tu API Key en la barra lateral para continuar."); st.stop()

    rag = RAGBibliaWeb(Path('rag_biblia/embeddings'), st.session_state.groq_api_key)
    with st.spinner("Inicializando sistemas..."): systems = rag._cargar_sistema(with_reranker=st.session_state.use_reranker)

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            content = msg["content"]
            if msg["role"] == "assistant" and "fuentes" in msg:
                content = enrich_text_with_tooltips(content, msg["fuentes"])
                st.markdown(content, unsafe_allow_html=True)
            else:
                st.markdown(content)
                
            if msg["role"] == "assistant":
                if "fuentes" in msg:
                    with st.expander("📚 Fragmentos Consultados"):
                        for f in msg["fuentes"]:
                            score_val = (f.get('score_rerank', f['score']) if f.get('score_rerank') else f['score']) * 100
                            
                            # Añadir enlace si es una encíclica
                            is_enciclica = f.get('testamento') == 'Enciclica' or f.get('source') == 'enciclica'
                            if is_enciclica:
                                url = get_enciclica_url(f['libro'])
                                if url:
                                    st.markdown(f"🔹 **[{f['libro']} {f['capitulo']}]({url})** ({score_val:.1f}%)")
                                else:
                                    st.write(f"🔹 **{f['libro']} {f['capitulo']}** ({score_val:.1f}%)")
                            else:
                                st.write(f"🔹 **{f['libro']} {f['capitulo']}** ({score_val:.1f}%)")
                            
                            st.caption(f['contenido'][:200] + "...")
                if "tokens" in msg and msg["tokens"] > 0:
                    st.caption(f"💾 Tokens: {msg['tokens']}")

    if prompt := st.chat_input("Escribe tu consulta..."):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"): st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("🔍 Buscando en las Escrituras y el Magisterio..."):
                # MAP UI names to DB metadata tags
                # "Catecismo" -> "Dogma"
                # "Derecho Canónico" -> "Canonico"
                db_filter = filtro_test
                if filtro_test == "Catecismo":
                    db_filter = "Dogma"
                elif filtro_test == "Derecho Canónico":
                    db_filter = "Canonico"
                elif filtro_test == "Encíclicas":
                    db_filter = "Enciclica"
                
                if st.session_state.use_reranker:
                    candidatos = rag.buscar_fragmentos(prompt, top_k=20, filtro_testamento=db_filter if db_filter != "Todos" else None)
                    finales = rag.re_rank(prompt, candidatos, top_n=top_k_final)
                else:
                    finales = rag.buscar_fragmentos(prompt, top_k=top_k_final, filtro_testamento=db_filter if db_filter != "Todos" else None)
            
            stream, err = rag.generar_respuesta_stream(prompt, finales, historial=st.session_state.messages, system_prompt_type=estilo)
            
            if err: st.error(err); st.stop()
            
            tokens_usados = 0
            def stream_gen():
                nonlocal tokens_usados
                for chunk in stream:
                    if hasattr(chunk, 'usage') and chunk.usage: tokens_usados = chunk.usage.total_tokens
                    if chunk.choices and chunk.choices[0].delta.content: yield chunk.choices[0].delta.content
            
            respuesta = st.write_stream(stream_gen())
            
            if tokens_usados == 0: tokens_usados = int(len(respuesta) / 4) + 500
            
            fuentes = [{"libro": f["libro"], "capitulo": f["capitulo"], "contenido": f["contenido"], "score": f.get("score_rerank", f["score"]), "testamento": f.get("testamento", ""), "source": f.get("source", "")} for f in finales]
            
            st.session_state.messages.append({"role": "assistant", "content": respuesta, "fuentes": fuentes, "tokens": tokens_usados})
            st.rerun()

if __name__ == "__main__":
    main()
