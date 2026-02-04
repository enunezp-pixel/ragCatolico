# 📖 Sistema RAG Católico (ragCatolico)

Sistema de Recuperación y Generación Aumentada (RAG) para realizar consultas semánticas sobre textos bíblicos y dogma católico utilizando embeddings y Groq LLM.

## 🎯 Características

- **Búsqueda Semántica**: 3,487 fragmentos bíblicos indexados con embeddings
- **Expansión**: Soporte para Catecismo y Derecho Canónico (en proceso)
- **Generación con LLM**: Respuestas fundamentadas usando Groq (llama-3.3-70b-versatile)
- **Filtros Inteligentes**: Por testamento, libro, y relevancia
- **Interfaz Web**: Aplicación Flask para consultas interactivas
- **API REST**: Endpoints para integración con otras aplicaciones

## 🏗️ Arquitectura

```
┌─────────────────┐
│ Usuario         │
│ (Web / CLI)     │
└────────┬────────┘
         │
         v
┌─────────────────────────────────────────┐
│ Query: "¿Cómo creó Dios el mundo?"      │
└────────┬────────────────────────────────┘
         │
         v
┌─────────────────────────────────────────┐
│ Embedding Model (sentence-transformers) │
│ paraphrase-multilingual-MiniLM-L12-v2   │
└────────┬────────────────────────────────┘
         │
         v
┌─────────────────────────────────────────┐
│ Vector Similarity Search                │
│ 3,487 fragmentos → Top-K más relevantes │
└────────┬────────────────────────────────┘
         │
         v
┌─────────────────────────────────────────┐
│ Groq LLM (llama-3.3-70b-versatile)      │
│ + System Prompt (Exégesis Bíblica)      │
└────────┬────────────────────────────────┘
         │
         v
┌─────────────────────────────────────────┐
│ Respuesta + Referencias Bíblicas        │
└─────────────────────────────────────────┘
```

## 📁 Estructura del Proyecto

```
/opt/ragCatolico/            # 📂 Directorio de Despliegue Estándar
├── rag_groq.py              # 🎯 Sistema RAG completo (CLI)
├── app_web.py               # 🌐 Aplicación web Flask
├── generar_embeddings.py    # 🔢 Generador de embeddings
├── estructura_mejorado.py   # 📄 Procesador de textos bíblicos
├── pruebas_rag.py           # 🧪 Suite de pruebas
├── rag_biblia/              # 📦 Datos procesados
│   ├── biblia_fragmentos.json      # 3,487 fragmentos (~500 palabras)
│   ├── biblia_completa.json        # 1,343 capítulos completos
│   └── fragmentos_embeddings.npy   # Vectores pre-calculados
├── txt/                     # 📚 Textos fuente originales
├── PREGUNTAS_TEST.md        # 📋 Batería de pruebas
└── README.md                # 📖 Este archivo
```

## 🚀 Instalación

### Requisitos

```bash
pip install sentence-transformers numpy groq flask
```

### Variables de Entorno

```bash
export GROQ_API_KEY="tu_api_key_aqui"
```

## 💻 Uso

### Modo CLI (Línea de Comandos)

```bash
# Consulta única
python3 rag_groq.py --query "¿Qué enseña Jesús sobre el amor?"

# Con filtro de testamento
python3 rag_groq.py --query "Historia del diluvio" --testamento antiguo

# Modo interactivo
python3 rag_groq.py
```

### Modo Web

```bash
python3 app_web.py
# Abre http://localhost:5000
```

### API REST

```bash
# Endpoint de búsqueda
curl -X POST http://localhost:5000/api/search \
  -H "Content-Type: application/json" \
  -d '{"query": "¿Quién fue David?", "top_k": 3}'
```

## 🧪 Pruebas

```bash
# Ejecutar suite de pruebas
python3 pruebas_rag.py

# Pruebas con batería predefinida
python3 pruebas_rag.py --test-file PREGUNTAS_TEST.md
```

## 📊 Datos

- **Fragmentos**: 3,487 chunks de ~500 palabras (6 MB)
- **Embeddings**: Vectores de 384 dimensiones
- **Modelo**: paraphrase-multilingual-MiniLM-L12-v2
- **Cobertura**: Antiguo y Nuevo Testamento completos

## 🔗 Integración con GitHub + Jira

Este proyecto usa el plugin de GitHub para Atlassian:

### Convención de Commits

```bash
# Vincular commit con issue de Jira
git commit -m "KAN-XX: Descripción del cambio"

# Ejemplos
git commit -m "KAN-1: Implementar filtro por libro bíblico"
git commit -m "KAN-2: Optimizar búsqueda semántica"
git commit -m "KAN-3: Agregar tests de integración"
```

### Workflow de Branches

```bash
# Crear branch desde issue
git checkout -b feature/KAN-XX-descripcion

# Ejemplo
git checkout -b feature/KAN-1-filtro-libro
git checkout -b bugfix/KAN-5-error-embeddings
```

## 🛠️ Configuración Avanzada

### Personalizar System Prompt

Edita `sugerencias_system_prompt.txt` para ajustar el comportamiento de exégesis del LLM.

### Ajustar Parámetros de Búsqueda

```python
# En rag_groq.py
top_k = 5          # Número de fragmentos a recuperar
temperature = 0.1  # Creatividad del LLM (0.0-1.0)
max_tokens = 4000  # Longitud máxima de respuesta
```

## 📈 Roadmap

- [ ] KAN-1: Agregar filtro por libro específico
- [ ] KAN-2: Implementar caché de respuestas frecuentes
- [ ] KAN-3: Añadir soporte para múltiples idiomas
- [ ] KAN-4: Crear API GraphQL
- [ ] KAN-5: Dashboard de métricas y analytics
- [ ] KAN-6: Exportar respuestas a PDF/DOCX
- [ ] KAN-7: Sistema de feedback de calidad

## 👥 Contribuir

1. Crea un issue en Jira para discutir el cambio
2. Crea un branch: `git checkout -b feature/KAN-XX-descripcion`
3. Commit con referencia: `git commit -m "KAN-XX: Descripción"`
4. Push: `git push origin feature/KAN-XX-descripcion`
5. Crea un Pull Request vinculado al issue

## 📝 Licencia

Este proyecto es de código abierto para fines educativos y religiosos.

## 🙏 Créditos

- **Textos**: Biblia Reina-Valera 1960 + Dogma Católico
- **Embeddings**: sentence-transformers
- **LLM**: Groq (llama-3.3-70b-versatile)
- **Framework**: Flask, Python 3

---

**Proyecto:** ragCatolico  
**Jira:** [viajes (KAN)](https://viakes2026.atlassian.net/browse/KAN)  
**Versión:** 2.0.0

