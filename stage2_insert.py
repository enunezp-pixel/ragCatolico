import chromadb
import pickle
import sys
import os
import gc
import time
import traceback

# Force utf-8 stdout
sys.stdout.reconfigure(encoding='utf-8')

CHROMA_PATH = "rag_biblia/chroma_db"
INPUT_FILE = "catecismo_embeddings.pkl"

def main():
    print("ROCKET [STAGE 2] Inserting Embeddings into DB (ULTRA-SAFE MODE)...", flush=True)
    
    try:
        if not os.path.exists(INPUT_FILE):
            print(f"ERROR: {INPUT_FILE} not found.")
            return

        print(f"   Loading {INPUT_FILE}...", flush=True)
        with open(INPUT_FILE, "rb") as f:
            data = pickle.load(f)
            
        all_data = data["data"]
        embeddings = data["embeddings"]
        # Free data immediately if possible
        del data
        gc.collect()
        
        print(f"   Loaded {len(all_data)} items.", flush=True)
        
        print("   Connecting to DB...", flush=True)
        chroma_client = chromadb.PersistentClient(path=CHROMA_PATH)
        collection = chroma_client.get_collection(name="biblia")
        print(f"   DB connected. Current count: {collection.count()}", flush=True)
        
        BATCH_SIZE = 100
        print(f"   Upserting in batches of {BATCH_SIZE} with pauses...", flush=True)
        
        for i in range(0, len(all_data), BATCH_SIZE):
            batch = all_data[i:i+BATCH_SIZE]
            batch_ids = [d['id'] for d in batch]
            batch_docs = [d['document'] for d in batch]
            batch_meta = [d['metadata'] for d in batch]
            batch_emb = embeddings[i:i+BATCH_SIZE].tolist()
            
            try:
                collection.upsert(
                    ids=batch_ids,
                    documents=batch_docs,
                    metadatas=batch_meta,
                    embeddings=batch_emb
                )
                print(f"   Batch {i//BATCH_SIZE + 1} completed ({min(i+BATCH_SIZE, len(all_data))}/{len(all_data)}).", flush=True)
                
                # Cleanup batch data
                del batch
                del batch_ids
                del batch_docs
                del batch_meta
                del batch_emb
                gc.collect()
                
                # Sleep to allow memory stabilization
                time.sleep(0.5)
                
            except Exception as e:
                print(f"   ERROR batch {i}: {e}", flush=True)
                traceback.print_exc()
                
        print("CHECK [STAGE 2] Complete.", flush=True)

    except Exception as global_e:
        print(f"CRITICAL ERROR in Stage 2: {global_e}")
        traceback.print_exc()

if __name__ == "__main__":
    main()
