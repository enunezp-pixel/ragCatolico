# Roadmap: Expansión Biblia RAG a Dogma Católico

Este documento detalla la estrategia técnica para integrar el **Dogma Católico** (Catecismo, Derecho Canónico, Documentos Conciliares) en el sistema RAG existente.

## 1. Fuentes de Datos Recomendadas
Para que el RAG sea fiable, se deben extraer textos de fuentes oficiales:
- **Catecismo de la Iglesia Católica (CEC)**: La base doctrinal.
- **Código de Derecho Canónico**: La base normativa.
- **Documentos del Concilio Vaticano II**: Fundamento teológico moderno.
- **Encíclicas Papales**: Magisterio ordinario.

## 2. Nueva Estructura de ChromaDB
Actualmente usamos una colección llamada `biblia`. Para la expansión, tenemos dos opciones:

### Opción A: Colección Unificada (Recomendada)
Añadir una metadata `fuente` (valor: "Biblia", "Catecismo", "Concilio") para filtrar en la búsqueda según el interés del usuario.
```python
# Ejemplo de búsqueda filtrada
results = collection.query(
    query_embeddings=[q_emb],
    where={"fuente": "Catecismo"}
)
```

### Opción B: Colecciones Separadas
Crear una colección `dogma` separada de `biblia`. Esto permite calibrar los parámetros de búsqueda de forma independiente.

## 3. Estrategia de Ingestión
1. **Normalización**: Convertir los textos (PDF/HTML) a formato `.txt` o `.json` limpio.
2. **Chunking Semántico**: A diferencia de la Biblia (donde se divide por capítulos), el Catecismo debe dividirse por **Numerales** (p.ej. [CEC 1213]). 
3. **Metadata Enriquecida**:
   - `tipo`: Dogma / Biblia / Normativa.
   - `tema`: Trinidad, Sacramentos, Gracia, etc.
   - `referencia`: Numeral o Artículo.

## 4. Cambios en el Prompt del Sistema
El sistema debe ser capaz de discernir entre una consulta bíblica y una dogmática.
- **Biblia**: "¿Qué dice Jesús sobre...?"
- **Dogma**: "¿Cuál es el dogma sobre la Inmaculada Concepción?"
- **Intersección**: "¿Cómo fundamenta el Catecismo el bautismo en las Escrituras?"

## 5. Próximos Pasos (Checklist)
- [ ] Recopilar archivos `.txt` del Catecismo y Derecho Canónico.
- [ ] Crear script `importar_dogma.py` siguiendo la lógica de `estructura_mejorado.py`.
- [ ] Actualizar `app_web.py` para incluir selector de fuentes (Biblia / Dogma / Ambos).

---
> [!TIP]
> Dado que el Raspberry Pi tiene recursos limitados, al aumentar el volumen de datos (CEC + Biblia), es vital mantener el **Reranking limitado** (como el actual pool de 6 fragmentos) para evitar esperas largas.