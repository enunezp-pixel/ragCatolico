import os
import sys
from pathlib import Path

# Mock streamlit session state if needed, or just test the class
sys.path.insert(0, '/app')

try:
    from rag_groq import RAGBibliaGroq
    print("Imports OK")
    
    api_key = os.environ.get('GROQ_API_KEY', 'fake_key')
    print(f"API Key: {api_key[:10]}...")
    
    rag = RAGBibliaGroq(Path('rag_biblia/embeddings'), api_key)
    print("RAG Initialized")
    
    print("Starting search...")
    res = rag.buscar_fragmentos('¿Qué es la fe?', top_k=3)
    print(f"Search DONE. Found {len(res)} results.")
    
except Exception as e:
    print(f"ERROR: {e}")
    import traceback
    traceback.print_exc()
