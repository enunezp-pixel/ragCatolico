from sentence_transformers import SentenceTransformer
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity
import sys

# Redirect stdout to ensure we see output clearly
sys.stdout.reconfigure(encoding='utf-8')

model_name = 'paraphrase-multilingual-MiniLM-L12-v2'
print(f"Loading model: {model_name}")
model = SentenceTransformer(model_name)

query1 = "¿Qué es la transubstanciación?"
query2 = "transubstanciación"

doc_text = """[Catecismo 1376] El Concilio de Trento resume la fe católica cuando afirma: "Porque Cristo, nuestro Redentor, dijo que lo que ofrecía bajo la especie de pan era verdaderamente su Cuerpo, se ha mantenido siempre en la Iglesia esta convicción, que declara de nuevo el Santo Concilio: por la consagración del pan y del vino se opera la conversión de toda la substancia del pan en la substancia del Cuerpo de Cristo nuestro Señor y de toda la substancia del vino en la substancia de su Sangre; la Iglesia católica ha llamado justa y apropiadamente a este cambio transubstanciación" (DS 1642)."""

print("Encoding...")
q1_emb = model.encode([query1])
q2_emb = model.encode([query2])
doc_emb = model.encode([doc_text])

sim1 = cosine_similarity(q1_emb, doc_emb)[0][0]
sim2 = cosine_similarity(q2_emb, doc_emb)[0][0]

print(f"Similarity Q1 ('{query1}'): {sim1:.4f}")
print(f"Similarity Q2 ('{query2}'): {sim2:.4f}")

# Check similarity with "Deuteronomio" result which had Dist: 0.6099 (Sim ~0.8?)
# Wait, Chroma L2 dist 0.6 => Sim ?
# Euclidean dist d = sqrt(2(1-cos)). d^2 = 2(1-cos).
# 0.6099^2 = 0.372. 0.372 = 2 - 2cos. 2cos = 1.628. cos = 0.814.
# So we are looking for sim > 0.814 to be in top 30.

doc_deut = "[Antiguo Testamento] DEUTERONOMIO 7" 
# (This is just title, real content probably has text. But let's check title embed just in case)
doc_deut_emb = model.encode([doc_deut])
sim_deut = cosine_similarity(q1_emb, doc_deut_emb)[0][0]
print(f"Similarity Q1 vs 'DEUTERONOMIO 7': {sim_deut:.4f}")
