from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import sys

# Redirect stdout
sys.stdout.reconfigure(encoding='utf-8')

query = "transubstanciación"
doc_text = """[Catecismo 1376] El Concilio de Trento resume la fe católica cuando afirma: "Porque Cristo, nuestro Redentor, dijo que lo que ofrecía bajo la especie de pan era verdaderamente su Cuerpo... la Iglesia católica ha llamado justa y apropiadamente a este cambio transubstanciación"."""

models_to_test = [
    'sentence-transformers/all-MiniLM-L6-v2',
    'intfloat/multilingual-e5-small'
]

print(f"Goal: Find a model that gives high similarity for '{query}' vs Doc.")

for m_name in models_to_test:
    print(f"\nTesting: {m_name}")
    try:
        model = SentenceTransformer(m_name)
        
        # e5 needs prefixes
        if 'e5' in m_name:
            q_input = f"query: {query}"
            d_input = f"passage: {doc_text}"
        else:
            q_input = query
            d_input = doc_text
            
        q_emb = model.encode([q_input])
        d_emb = model.encode([d_input])
        
        sim = cosine_similarity(q_emb, d_emb)[0][0]
        print(f"Similarity: {sim:.4f}")
    except Exception as e:
        print(f"Error loading {m_name}: {e}")
