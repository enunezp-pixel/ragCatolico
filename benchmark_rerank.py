import time
import os
from sentence_transformers import CrossEncoder

print("Cargando modelo...")
model = CrossEncoder('cross-encoder/mmarco-mMiniLMv2-L12-H384-v1')

query = "¿Qué dice Hebreos 11:1 sobre la fe?"
docs = ["Este es un documento de prueba " + str(i) for i in range(100)]
pares = [[query, d] for d in docs]

print(f"Reranking 100 fragmentos...")
# Pre-warm
model.predict(pares[:1])

start = time.time()
scores = model.predict(pares)
end = time.time()
print(f"Tiempo para 100 fragmentos: {end - start:.2f} segundos")

print(f"Reranking 40 fragmentos...")
start = time.time()
scores = model.predict(pares[:40])
end = time.time()
print(f"Tiempo para 40 fragmentos: {end - start:.2f} segundos")

print(f"Reranking 20 fragmentos...")
start = time.time()
scores = model.predict(pares[:20])
end = time.time()
print(f"Tiempo para 20 fragmentos: {end - start:.2f} segundos")