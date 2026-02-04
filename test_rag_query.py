import sys
sys.path.insert(0, '/app')
from rag_groq import RAGBibliaGroq
import os

print('Inicializando RAG...')
rag = RAGBibliaGroq()
print('RAG inicializado correctamente')

print('Probando búsqueda...')
try:
    fragmentos = rag.buscar_fragmentos('transubstanciación', 5)
    print(f'Encontrados {len(fragmentos)} fragmentos')
    for i, frag in enumerate(fragmentos[:3]):
        print(f'{i+1}. {frag["metadata"]["libro"]} {frag["metadata"]["capitulo"]}: {frag["document"][:80]}...')
except Exception as e:
    print(f'ERROR: {e}')
    import traceback
    traceback.print_exc()
