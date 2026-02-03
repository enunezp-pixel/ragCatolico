# 🏗️ Arquitectura del Sistema RAG Bíblico

## 📋 Índice

1. [Vista General](#vista-general)
2. [Componentes](#componentes)
3. [Flujo de Datos](#flujo-de-datos)
4. [Modelos y Datos](#modelos-y-datos)
5. [APIs](#apis)
6. [Decisiones de Diseño](#decisiones-de-diseño)

---

## Vista General

Sistema de **Retrieval-Augmented Generation (RAG)** para consultas sobre textos bíblicos. Combina búsqueda semántica con generación de lenguaje natural para proporcionar respuestas fundamentadas en las Escrituras.

### Stack Tecnológico

| Componente | Tecnología | Propósito |
|------------|-----------|-----------|
| **Embeddings** | sentence-transformers | Vectorización de texto |
| **Modelo** | paraphrase-multilingual-MiniLM-L12-v2 | Embeddings multilingües |
| **LLM** | Groq (llama-3.3-70b-versatile) | Generación de respuestas |
| **Web Framework** | Flask | Aplicación web |
| **Vector Search** | NumPy (cosine similarity) | Búsqueda de similitud |
| **Datos** | JSON | Almacenamiento de fragmentos |

---

## Componentes

### 1. Procesamiento de Textos (`estructura_mejorado.py`)

**Responsabilidad**: Convertir textos bíblicos crudos en fragmentos estructurados.

```python
Entrada: txt/*.txt (textos bíblicos raw)
         ↓
    Procesamiento:
    - Detectar libro, capítulo, versículo
    - Limpiar formato
    - Agregar metadatos
         ↓
Salida: rag_biblia/biblia_fragmentos.json
        rag_biblia/biblia_completa.json
```

**Características**:
- Fragmentos de ~500 palabras para contexto óptimo
- Preserva estructura libro/capítulo/versículo
- Metadatos: testamento, género literario

### 2. Generación de Embeddings (`generar_embeddings.py`)

**Responsabilidad**: Crear vectores semánticos de los fragmentos.

```python
Modelo: paraphrase-multilingual-MiniLM-L12-v2
Dimensiones: 384
Proceso:
  1. Cargar fragmentos JSON
  2. Generar embedding por fragmento
  3. Guardar como NumPy array (.npy)
```

**Características**:
- Batch processing para eficiencia
- Normalización L2 de vectores
- Soporte multilingüe (español optimizado)

### 3. Sistema RAG Principal (`rag_groq.py`)

**Responsabilidad**: Orquestar búsqueda y generación.

#### Clase Principal: `RAGBiblia`

```python
class RAGBiblia:
    def __init__(self):
        self.fragmentos = []        # Textos bíblicos
        self.embeddings = []        # Vectores
        self.modelo_embedding = ... # SentenceTransformer
        self.cliente_groq = ...     # Groq client
    
    def buscar_relevante(query, top_k=5, filtro_testamento=None):
        """Búsqueda semántica"""
        # 1. Convertir query a embedding
        # 2. Calcular similitud coseno
        # 3. Retornar top-K fragmentos
    
    def generar_respuesta(query, fragmentos):
        """Generar con LLM"""
        # 1. Construir prompt con contexto
        # 2. Llamar a Groq API
        # 3. Formatear respuesta
```

#### Flujo de Consulta

```
Usuario: "¿Cómo creó Dios el mundo?"
    ↓
[1] Embedding de Query (384 dim)
    ↓
[2] Búsqueda Semántica
    - Similitud coseno con 3,487 fragmentos
    - Filtrar por testamento (opcional)
    - Seleccionar top-5
    ↓
[3] Fragmentos Recuperados:
    - Génesis Cap. 1 (0.92 score)
    - Génesis Cap. 2 (0.88 score)
    - Juan Cap. 1 (0.85 score)
    ↓
[4] Construcción de Prompt:
    System: [Instrucciones de exégesis]
    Context: [5 fragmentos bíblicos]
    Query: "¿Cómo creó Dios el mundo?"
    ↓
[5] Groq LLM → Respuesta + Referencias
    ↓
[6] Output JSON:
    {
        "respuesta": "...",
        "fuentes": [...],
        "tokens": 2763
    }
```

### 4. Aplicación Web (`app_web.py`)

**Responsabilidad**: Interfaz de usuario y API REST.

#### Endpoints

| Ruta | Método | Descripción |
|------|--------|-------------|
| `/` | GET | Interfaz web HTML |
| `/api/search` | POST | Búsqueda RAG |
| `/api/health` | GET | Health check |
| `/api/stats` | GET | Estadísticas del sistema |

#### Ejemplo de Request

```bash
curl -X POST http://localhost:5000/api/search \
  -H "Content-Type: application/json" \
  -d '{
    "query": "¿Quién fue David?",
    "top_k": 3,
    "testamento": "antiguo"
  }'
```

#### Ejemplo de Response

```json
{
  "query": "¿Quién fue David?",
  "respuesta": "David fue el segundo rey de Israel...",
  "fuentes": [
    {
      "libro": "1 Samuel",
      "capitulo": 16,
      "texto": "...",
      "score": 0.94
    }
  ],
  "tokens_usados": 1842,
  "tiempo_ms": 1250
}
```

### 5. Sistema de Pruebas (`pruebas_rag.py`)

**Responsabilidad**: Testing y validación de calidad.

```python
Tests incluidos:
- Búsqueda semántica (precisión)
- Generación con LLM (coherencia)
- Filtros (testamento, libro)
- Manejo de errores
- Performance (latencia)
```

---

## Flujo de Datos

### Inicialización (One-time)

```mermaid
graph TD
    A[txt/*.txt Textos Crudos] --> B[estructura_mejorado.py]
    B --> C[biblia_fragmentos.json]
    B --> D[biblia_completa.json]
    C --> E[generar_embeddings.py]
    E --> F[fragmentos_embeddings.npy]
```

### Runtime (Cada Consulta)

```mermaid
graph TD
    A[Usuario Query] --> B[Embedding Model]
    B --> C[Vector 384-dim]
    C --> D[Cosine Similarity]
    D --> E[Top-K Fragmentos]
    E --> F[Prompt Engineering]
    F --> G[Groq LLM]
    G --> H[Respuesta]
    H --> I[Usuario]
```

---

## Modelos y Datos

### Estructura de Fragmento

```json
{
  "id": "gen_001_001",
  "libro": "Génesis",
  "capitulo": 1,
  "versiculo_inicio": 1,
  "versiculo_fin": 31,
  "testamento": "Antiguo",
  "texto": "En el principio creó Dios los cielos y la tierra...",
  "palabras": 487,
  "genero": "narrativa"
}
```

### Embedding Vector

```python
Shape: (3487, 384)
Type: float32
Normalization: L2 (unit vectors)
Model: paraphrase-multilingual-MiniLM-L12-v2
```

### System Prompt (Exégesis)

Ver `sugerencias_system_prompt.txt` para el prompt completo.

**Principios clave**:
1. **Sola Scriptura**: Solo texto bíblico
2. **Contexto**: No citar aislado
3. **Precisión**: Citar libro + capítulo + versículo
4. **Honestidad**: Reconocer límites
5. **Hermenéutica**: Interpretar según género literario

---

## APIs

### Python API (Programática)

```python
from rag_groq import RAGBiblia

# Inicializar
rag = RAGBiblia(api_key="...")

# Búsqueda simple
fragmentos = rag.buscar_relevante(
    query="amor al prójimo",
    top_k=5
)

# Búsqueda con filtro
fragmentos = rag.buscar_relevante(
    query="milagros de Jesús",
    top_k=3,
    filtro_testamento="nuevo"
)

# Búsqueda + Generación
resultado = rag.consultar(
    query="¿Qué enseña Pablo sobre la fe?",
    top_k=5,
    filtro_testamento="nuevo"
)
print(resultado['respuesta'])
print(resultado['fuentes'])
```

### REST API

Ver sección **Aplicación Web** arriba.

---

## Decisiones de Diseño

### ¿Por qué Fragmentos de ~500 Palabras?

- **Balance contexto/precisión**: Suficiente contexto sin ruido
- **Límites de embedding model**: Modelos BERT tienen límite de tokens
- **Performance**: Búsqueda más rápida con chunks pequeños

### ¿Por qué paraphrase-multilingual-MiniLM-L12-v2?

| Criterio | Decisión |
|----------|----------|
| **Multilingüe** | Optimizado para español |
| **Tamaño** | 420 MB (deployable) |
| **Velocidad** | ~5ms por embedding |
| **Calidad** | SOTA para paraphrase tasks |

### ¿Por qué Groq + llama-3.3-70b?

- **Velocidad**: 500+ tokens/s (10x más rápido que OpenAI)
- **Costo**: Más económico
- **Calidad**: Excelente para tareas de razonamiento
- **Context window**: 128K tokens

### ¿Por qué No Vector DB (Pinecone/Weaviate)?

**Para este proyecto**:
- Solo 3,487 vectores (caben en RAM)
- NumPy cosine similarity es suficientemente rápido (<50ms)
- Evita dependencias externas
- Simplifica deployment

**Cuándo usar Vector DB**:
- >100K vectores
- Actualizaciones frecuentes
- Múltiples usuarios concurrentes
- Filtros complejos

### ¿Por qué JSON en vez de Base de Datos?

**Pros**:
- Datos estáticos (no cambian frecuentemente)
- Fácil versionamiento (Git)
- Sin setup de infraestructura
- Portable

**Cuándo migrar a DB**:
- Múltiples biblias/versiones
- Anotaciones de usuarios
- Analytics en tiempo real

---

## 🔮 Evolución Futura

### Fase 2: Escalabilidad

- [ ] Migrar a Vector DB (Qdrant/Milvus)
- [ ] Caché de consultas frecuentes (Redis)
- [ ] Load balancing con múltiples workers

### Fase 3: Features Avanzadas

- [ ] Búsqueda por similitud conceptual (temas)
- [ ] Comparación entre versiones bíblicas
- [ ] Análisis de sentimiento
- [ ] Extracción de entidades (personas, lugares)

### Fase 4: Integraciones

- [ ] Bot de Telegram/WhatsApp
- [ ] Plugin para estudio bíblico (Obsidian)
- [ ] API GraphQL
- [ ] Webhooks para eventos

---

## 📚 Referencias

- [RAG Paper (Lewis et al. 2020)](https://arxiv.org/abs/2005.11401)
- [Sentence-BERT](https://arxiv.org/abs/1908.10084)
- [Groq Documentation](https://console.groq.com/docs)
- [Vector Search Best Practices](https://www.pinecone.io/learn/vector-search/)

---

**Última actualización**: 2026-02-01  
**Versión**: 1.0.0  
**Mantenedor**: @viakes2026
