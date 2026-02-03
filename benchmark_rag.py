
import os
import json
import time
import requests
from typing import List, Dict
import chromadb
from sentence_transformers import SentenceTransformer
from groq import Groq
import google.generativeai as genai

# Configuración
GEMINI_API_KEY = "AIzaSyDbUzMKOBd6u4UXVrbwdYwkewVhMz4bVDc"
CHROMA_PATH = r"C:\Users\putam\.gemini\antigravity\playground\nodal-crater\rag_biblia\chroma_db"

def load_env():
    if os.path.exists("/etc/environment"):
        with open("/etc/environment", "r") as f:
            for line in f:
                if "=" in line:
                    key, value = line.strip().split("=", 1)
                    os.environ[key] = value.replace('"', '')

load_env()
GROQ_API_KEY = os.environ.get("GROQ_API_KEY")

genai.configure(api_key=GEMINI_API_KEY)
gemini_model = genai.GenerativeModel('gemini-1.5-flash')

class BenchmarkRAG:
    def __init__(self):
        self.groq_client = Groq(api_key=GROQ_API_KEY)
        self.chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
        self.collection = self.chroma_client.get_collection("biblia")
        self.embedding_model = SentenceTransformer('intfloat/multilingual-e5-small')

    def get_rag_response(self, query: str):
        # 1. Retrieval
        query_emb = self.embedding_model.encode([f"query: {query}"], convert_to_numpy=True)[0].tolist()
        results = self.collection.query(query_embeddings=[query_emb], n_results=6)
        
        contexto = "\n\n".join([f"--- FUENTE: {m['libro']} {m.get('capitulo', '')} ---\n{d}" 
                               for m, d in zip(results['metadatas'][0], results['documents'][0])])
        
        # 2. Generation (usando el mismo prompt que la web)
        system_prompt = "Eres un experto en teología católica. Responde con precisión usando el contexto proporcionado."
        
        chat_completion = self.groq_client.chat.completions.create(
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": f"CONTEXTO:\n{contexto}\n\nPREGUNTA:\n{query}"}
            ],
            model="llama-3.3-70b-versatile",
        )
        return chat_completion.choices[0].message.content, contexto

    def get_gemini_response(self, query: str):
        response = gemini_model.generate_content(f"Responde como un experto en teología católica: {query}")
        return response.text

    def run_benchmark(self, questions: List[str]):
        report = "# Resultados de Benchmarking RAG-Biblia vs Gemini\n\n"
        
        for i, q in enumerate(questions):
            print(f"[{i+1}/{len(questions)}] Procesando: {q}")
            
            rag_output, context = self.get_rag_response(q)
            gemini_output = self.get_gemini_response(q)
            
            report += f"## Pregunta {i+1}: {q}\n\n"
            report += "### 🟢 RAG-Biblia (Con Contexto Local)\n"
            report += f"{rag_output}\n\n"
            report += "#### Contexto Recuperado:\n"
            report += f"```\n{context[:500]}...\n```\n\n"
            
            report += "### 🔵 Gemini (IA Comercial Sin Contexto)\n"
            report += f"{gemini_output}\n\n"
            report += "---\n\n"
            
            # Evitar rate limits
            time.sleep(2)
            
        return report

def main():
    questions = [
        # Biblia
        "¿Cuál es la promesa de Dios a Abraham en Génesis 12?",
        "Explica la parábola del Sembrador según el Evangelio de Mateo.",
        "¿Qué dice San Pablo sobre la caridad en 1 Corintios 13?",
        "Menciona las Bienaventuranzas según el Sermón de la Montaña (Mateo 5).",
        "¿Cuál es el significado del Salmo 23 ('El Señor es mi pastor')?",
        "Resume la visión de los huesos secos en Ezequiel 37.",
        "¿Qué dice el prólogo del Evangelio de Juan (Juan 1, 1-14) sobre el Verbo?",
        # Derecho Canónico
        "¿Qué es un 'impedimento dirimente' en el matrimonio?",
        "¿Cuáles son las obligaciones fundamentales de los fieles laicos?",
        "¿Qué requisitos se necesitan para ser padrino de bautismo?",
        "¿Cuál es la pena canónica por el aborto procurado según el canon 1398?",
        "Define la potestad de régimen en la Iglesia según el canon 129.",
        "¿Qué es un 'administrador apostólico' y cuándo se nombra?",
        "¿Cuál es la función del Consejo de Asuntos Económicos en una parroquia?",
        # Catecismo
        "¿Qué es la Transubstanciación?",
        "¿Cuáles son los cuatro pilares del Catecismo de la Iglesia Católica?",
        "Define el pecado original según el Magisterio (párrafos 396-406).",
        "¿Qué son las 'virtudes teologales' y cuáles son?",
        "Explica el dogma de la Inmaculada Concepción.",
        "¿Cuál es la definición de 'gracia santificante'?",
        # Encíclicas
        "¿Qué concepto introduce el Papa Francisco sobre la 'casa común' en Laudato si'?",
        "Según Fratelli tutti, ¿qué significa la 'amistad social'?",
        "¿Cuál es el núcleo de la encíclica Fides et Ratio de Juan Pablo II?",
        "¿Qué dice la encíclica Rerum Novarum sobre los derechos de los trabajadores?",
        "¿Cuál es el mensaje principal de Humanae Vitae (Pablo VI) sobre la transmisión de la vida?",
        "Explica el concepto de 'desarrollo humano integral' en Caritas in Veritate de Benedicto XVI."
    ]
    
    # Podríamos cargar más desde el archivo Markdown si quisiéramos automatizarlo al 100%
    
    benchmark = BenchmarkRAG()
    report = benchmark.run_benchmark(questions)
    
    with open("benchmark_report.md", "w", encoding="utf-8") as f:
        f.write(report)
    print("✅ Benchmark completado. Informe guardado en benchmark_report.md")

if __name__ == "__main__":
    main()
