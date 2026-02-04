# Documentación del Proceso de Ingesta Progresiva (ragCatolico)

Este documento describe la arquitectura y el flujo de trabajo del sistema de ingesta de documentos (Encíclicas, Derecho Canónico, etc.) optimizado para dispositivos con recursos limitados como la Raspberry Pi.

## 1. Problema Original
La ingesta inicial intentaba procesar todos los documentos, generar sus embeddings y realizar un único volcado (`upsert`) masivo a ChromaDB al final. 
- **Impacto:** Agotamiento de la memoria RAM (OOM - Out of Memory) y reinicio silencioso del contenedor sin guardar datos.

## 2. Solución: Ingesta Progresiva (Batch Saving)
Se ha refactorizado el script `ingest_enciclicas.py` para operar en un flujo de **Archivo por Archivo**:

1. **Lectura y Segmentación:** Se procesa un único archivo de texto.
2. **Generación de Embeddings:** Se generan los vectores solo para ese archivo (usando `batch_size=4` para SentenceTransformers).
3. **Persistencia Inmediata:** Se realiza el `upsert` a ChromaDB antes de pasar al siguiente archivo.
4. **Limpieza de Memoria:** Python libera los objetos temporales del archivo procesado, manteniendo el consumo de RAM constante y bajo.

## 3. Guía de Ejecución

### Ejecución en Segundo Plano (Recomendado)
Para lanzar la ingesta sin bloquear la terminal y con registro de logs:
```bash
docker exec -d rag-catolico-streamlit sh -c 'python3 -u ingest_enciclicas.py > /app/ingest.log 2>&1'
```

### Monitoreo de Progreso
- **Logs en tiempo real:** `docker exec rag-catolico-streamlit tail -f /app/ingest.log`
- **Recuento de base de datos:**
```python
import chromadb
client = chromadb.PersistentClient(path='/app/rag_biblia/chroma_db')
count = client.get_collection('biblia').count()
print(f"Total: {count}")
```

## 4. Estructura de Datos (Metadatos)
Cada fragmento se guarda con la siguiente estructura para facilitar el filtrado en la UI:
- `id`: `ENC {pope} {title} {numeral} {index}` (Garantiza unicidad).
- `source`: `enciclica` (Para filtros).
- `libro`: Título de la encíclica.
- `capitulo`: Numeral o fragmento.
- `testamento`: `Enciclica`.

## 5. Mantenimiento y Recuperación
Si el proceso se interrumpe:
- **Idempotencia:** Al usar `upsert`, si se relanza el script, no habrá duplicados; simplemente se sobrescribirán los existentes con los mismos IDs.
- **Salud del Servidor:** Monitorear el uso de swap con `free -h` si el tiempo de respuesta del RAG aumenta durante la ingesta.
