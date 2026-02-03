
import os
import re
import json
import argparse
import numpy as np
import chromadb
from pathlib import Path
from typing import List, Dict, Optional
from sentence_transformers import SentenceTransformer
from datetime import datetime

class GeneradorEmbeddingsEnciclicas:
    def __init__(self, modelo_nombre: str = 'intfloat/multilingual-e5-small'):
        self.modelo_nombre = modelo_nombre
        print(f"Cargando modelo: {modelo_nombre}...")
        self.modelo = SentenceTransformer(modelo_nombre)
        
    def limpiar_texto(self, texto: str) -> str:
        # Eliminar saltos de línea excesivos y espacios
        texto = re.sub(r'\s+', ' ', texto)
        return texto.strip()

    def procesar_archivo(self, file_path: Path) -> List[Dict]:
        with open(file_path, 'r', encoding='utf-8') as f:
            lineas = f.readlines()
            
        # Extraer título del nombre del archivo (quitando la fecha si existe)
        title = file_path.stem
        # Ej: "Laudato si' (24 de mayo de 2015)" -> "Laudato si'"
        title = re.sub(r'\(.*\)', '', title).strip()
        
        texto_completo = "".join(lineas)
        
        # Estrategia de segmentación: por numerales al inicio de párrafo
        # Buscamos: inicio de línea, opcionalmente espacios, número, punto, espacio/texto
        # O también número solo en una línea (como vimos en Laudato si)
        
        # Unimos líneas para facilitar regex multilínea
        fragmentos_raw = re.split(r'\n\s*(\d+)\s*\.\s*', texto_completo)
        
        fragmentos = []
        
        # El primero suele ser la introducción o cabecera
        if fragmentos_raw[0].strip():
            intro = self.limpiar_texto(fragmentos_raw[0])
            if len(intro) > 50:
                fragmentos.append({
                    'id': f"ENC {title} Intro",
                    'libro': title,
                    'capitulo': "Introducción",
                    'contenido': f"passage: [{title} - Intro] {intro}",
                    'source': 'enciclica',
                    'testamento': 'Enciclica'
                })
        
        # Los siguientes vienen en pares (número, texto)
        pope = file_path.parent.name
        for i in range(1, len(fragmentos_raw), 2):
            numeral = fragmentos_raw[i]
            texto = fragmentos_raw[i+1] if (i+1) < len(fragmentos_raw) else ""
            
            texto_limpio = self.limpiar_texto(texto)
            if not texto_limpio:
                continue
                
            fragmentos.append({
                'id': f"ENC {pope} {title} {numeral} {i}", # Added Pope and index i to guarantee uniqueness
                'libro': title,
                'capitulo': numeral,
                'contenido': f"passage: [{title} {numeral}] {texto_limpio}",
                'source': 'enciclica',
                'testamento': 'Enciclica'
            })
            
        return fragmentos

    def generar_embeddings(self, fragmentos: List[Dict], batch_size: int = 4):
        print(f"Generando embeddings para {len(fragmentos)} fragmentos...")
        contenidos = [f['contenido'] for f in fragmentos]
        return self.modelo.encode(contenidos, batch_size=batch_size, convert_to_numpy=True)

    def guardar_chroma(self, fragmentos: List[Dict], embeddings: np.ndarray, db_path: str):
        print(f"Upserting a ChromaDB en {db_path}...")
        client = chromadb.PersistentClient(path=db_path)
        collection = client.get_or_create_collection("biblia")
        
        ids = [f['id'] for f in fragmentos]
        docs = [f['contenido'] for f in fragmentos] # Guardamos el contenido para el RAG
        # La metadata no debe incluir el contenido original para no ocupar tanto
        metadatas = [{k: v for k, v in f.items() if k != 'contenido'} for f in fragmentos]
        
        # Chroma espera listas
        collection.upsert(
            embeddings=embeddings.tolist(),
            documents=docs,
            metadatas=metadatas,
            ids=ids
        )
        print(f"✅ Upsert completado: {len(ids)} fragmentos.")

def main():
    base_dir = Path("./sources/dogma/enciclicas")
    db_path = "./rag_biblia/chroma_db"
    
    generador = GeneradorEmbeddingsEnciclicas()
    
    print(f"Buscando archivos en {base_dir}...")
    archivos = list(base_dir.glob("**/*.txt"))
    print(f"Encontrados {len(archivos)} archivos.")
    
    total_procesado = 0
    for arc in archivos:
        print(f"\n--- Procesando: {arc.name} ---")
        try:
            frags = generador.procesar_archivo(arc)
            if not frags:
                continue
                
            print(f"   -> {len(frags)} fragmentos hallados.")
            
            # Generar y guardar de inmediato para este archivo
            embeddings = generador.generar_embeddings(frags)
            generador.guardar_chroma(frags, embeddings, db_path)
            
            total_procesado += len(frags)
            print(f"   ✅ Acumulado: {total_procesado} fragmentos guardados.")
            
        except Exception as e:
            print(f"   ❌ Error en {arc.name}: {e}")
            
    print(f"\n🚀 PROCESO FINALIZADO. Total fragmentos: {total_procesado}")

if __name__ == "__main__":
    main()
