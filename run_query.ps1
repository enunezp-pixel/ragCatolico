$sshKey = "c:\Users\putam\.gemini\antigravity\playground\nodal-crater\.ssh\id_agent"
$piUser = "pi"
$piIp = "192.168.1.4"
$containerName = "rag-biblia-streamlit"

$content = @'
import os
import sys
from groq import Groq
import chromadb
from sentence_transformers import SentenceTransformer

# Forzar UTF-8
if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding='utf-8')

# Configuración
CHROMA_PATH = '/app/rag_biblia/chroma_db'
query = '¿Puede un sacerdote casado bajo el rito oriental celebrar en rito latino?'

client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_collection('biblia')
model = SentenceTransformer('intfloat/multilingual-e5-small')
groq_client = Groq(api_key=os.environ.get('GROQ_API_KEY'))

# Retrieval
query_emb = model.encode([f'query: {query}'], convert_to_numpy=True)[0].tolist()
results = collection.query(query_embeddings=[query_emb], n_results=8)

contexto = "\n\n".join([f"--- FUENTE: {m.get('libro', m.get('source', 'Desconocido'))} ---\n{d}" 
                       for m, d in zip(results['metadatas'][0], results['documents'][0])])

# Generation
system_prompt = 'Eres un experto en Derecho Canónico y teología católica. Responde con precisión usando el contexto proporcionado.'
response = groq_client.chat.completions.create(
    messages=[
        {'role': 'system', 'content': system_prompt},
        {'role': 'user', 'content': f'CONTEXTO:\n{contexto}\n\nPREGUNTA:\n{query}'}
    ],
    model='llama-3.3-70b-versatile',
)

print('--- RESPUESTA DEL RAG ---')
print(response.choices[0].message.content)
print('\n--- CONTEXTO RECUPERADO ---')
print(contexto[:1000] + '...')
'@

$content | ssh -i $sshKey "$piUser@$piIp" "cat > /tmp/query_rag.py"
ssh -i $sshKey "$piUser@$piIp" "docker cp /tmp/query_rag.py $containerName`:/app/query_rag.py"
ssh -i $sshKey "$piUser@$piIp" "docker exec $containerName python3 /app/query_rag.py"
