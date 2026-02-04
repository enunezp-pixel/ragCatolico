from sentence_transformers import SentenceTransformer, CrossEncoder
import time

print("--- DOWNLOAD START ---")
t0 = time.time()

print("1. Loading Bi-Encoder...")
m1 = SentenceTransformer('paraphrase-multilingual-MiniLM-L12-v2')
print(f"   Loaded in {time.time() - t0:.2f}s")

t1 = time.time()
print("2. Loading Cross-Encoder (L6)...")
m2 = CrossEncoder('cross-encoder/mmarco-mMiniLMv2-L6-H384-v1')
print(f"   Loaded in {time.time() - t1:.2f}s")

print(f"Total time: {time.time() - t0:.2f}s")
print("--- DOWNLOAD DONE ---")