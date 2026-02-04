#!/usr/bin/env python3
"""
Test RAG query end-to-end from command line
"""
import os
import sys
sys.path.insert(0, '/opt/ragBiblia')

from pathlib import Path
from temp_rag_groq import RAGBibliaGroq

print("=" * 60)
print("RAG END-TO-END TEST")
print("=" * 60)

api_key = os.environ.get("GROQ_API_KEY")
if not api_key:
    print("ERROR: GROQ_API_KEY not set")
    sys.exit(1)

print(f"\n✓ API Key found (length: {len(api_key)})")

try:
    print("\n[1/3] Initializing RAG system...")
    rag = RAGBibliaGroq(
        embeddings_dir=Path("/opt/ragBiblia/rag_biblia/embeddings"),
        groq_api_key=api_key
    )
    print("✓ RAG system initialized")
    
    print("\n[2/3] Running query...")
    query = "¿Qué es la fe?"
    print(f"Query: {query}")
    
    result = rag.consultar(query, top_k=3)
    
    print("\n[3/3] Results:")
    print("=" * 60)
    print(result['respuesta'])
    print("=" * 60)
    
    if 'fuentes' in result:
        print("\nSources:")
        for f in result['fuentes']:
            print(f"  - {f['libro']} {f['capitulo']}")
    
    print("\n✓ TEST PASSED")
    
except Exception as e:
    print(f"\n✗ TEST FAILED: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)
