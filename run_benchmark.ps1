$sshKey = "c:\Users\putam\.gemini\antigravity\playground\nodal-crater\.ssh\id_agent"
$piUser = "pi"
$piIp = "192.168.1.4"
$containerName = "rag-catolico-streamlit"

$content = @'
import os
import json
import time
import sys
import requests
from typing import List, Dict
import chromadb
from sentence_transformers import SentenceTransformer
from groq import Groq
import google.generativeai as genai

# Forzar UTF-8 para evitar caracteres extraños en logs
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding='utf-8')

# Configuración
GEMINI_API_KEY = "AIzaSyDbUzMKOBd6u4UXVrbwdYwkewVhMz4bVDc"
CHROMA_PATH = "/app/rag_biblia/chroma_db"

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
gemini_model = genai.GenerativeModel('gemini-1.5-flash-latest')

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
        
        contexto = "\n\n".join([f"--- FUENTE: {m.get('libro', m.get('source', 'Desconocido'))} ---\n{d}" 
                               for m, d in zip(results['metadatas'][0], results['documents'][0])])
        
        # 2. Generation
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
        try:
            response = gemini_model.generate_content(f"Responde como un experto en teología católica: {query}")
            return response.text
        except Exception as e:
            return f"Error Gemini: {str(e)}"

    def run_benchmark(self, questions: List[str]):
        report = "# Resultados de Benchmarking ragCatolico vs Gemini\n\n"
        
        for i, q in enumerate(questions):
            print(f"[{i+1}/{len(questions)}] Procesando: {q}")
            
            rag_output, context = self.get_rag_response(q)
            gemini_output = self.get_gemini_response(q)
            
            report += f"## Pregunta {i+1}: {q}\n\n"
            report += "### 🟢 ragCatolico (Con Contexto Local)\n"
            report += f"{rag_output}\n\n"
            report += "#### Contexto Recuperado:\n"
            report += f"```\n{context[:500]}...\n```\n\n"
            
            report += "### 🔵 Gemini (IA Comercial Sin Contexto)\n"
            report += f"{gemini_output}\n\n"
            report += "---\n\n"
            
            time.sleep(1)
            
        return report

def main():
    questions = [
        "¿Cuál es la promesa de Dios a Abraham en Génesis 12?",
        "Explica la parábola del Sembrador según el Evangelio de Mateo.",
        "¿Qué dice San Pablo sobre la caridad en 1 Corintios 13?",
        "¿Qué es un 'impedimento dirimente' en el matrimonio según el Código de Derecho Canónico?",
        "¿Qué es la Transubstanciación según el Catecismo?",
        "¿Qué concepto introduce el Papa Francisco sobre la 'casa común' en Laudato si'?",
        "¿Cuál es el núcleo de la encíclica Fides et Ratio de Juan Pablo II?",
        "¿Qué dice la encíclica Rerum Novarum sobre los derechos de los trabajadores?"
    ]
    
    benchmark = BenchmarkRAG()
    report = benchmark.run_benchmark(questions)
    
    with open("/app/benchmark_report.md", "w", encoding="utf-8") as f:
        f.write(report)
    print("✅ Benchmark completado. Informe guardado en /app/benchmark_report.md")

if __name__ == "__main__":
    main()
'@

$content | ssh -i $sshKey "$piUser@$piIp" "cat > /tmp/benchmark_rag.py"
ssh -i $sshKey "$piUser@$piIp" "docker cp /tmp/benchmark_rag.py $containerName`:/app/benchmark_rag.py"
ssh -i $sshKey "$piUser@$piIp" "docker exec $containerName python3 /app/benchmark_rag.py"
