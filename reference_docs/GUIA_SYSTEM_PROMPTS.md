# 📝 Guía de System Prompts

## Resumen

El sistema RAG de Biblia ahora soporta **5 estilos diferentes de respuesta** mediante system prompts configurables. Cada estilo está diseñado para diferentes necesidades de consulta bíblica.

---

## 🎯 Prompts Disponibles

### 1️⃣ **Simple** - Respuesta Simple y Clara (Estilo DeepSeek)
**Ideal para:** Consultas rápidas, respuestas directas sin análisis extenso

**Características:**
- ✅ Respuestas ultra-concisas: 1-3 oraciones máximo
- ✅ Estilo DeepSeek: directo, breve, preciso
- ✅ Responde SOLO lo preguntado, sin contexto adicional
- ✅ Usa conocimiento bíblico general + fragmentos
- ✅ Referencias bíblicas al final
- ❌ NO usa análisis paso a paso
- ❌ NO usa preámbulos ni explicaciones

**Ejemplo de uso:**
```bash
python3 rag_groq.py \
  --system-prompt simple \
  --query "¿Quiénes fueron los apóstoles?"
```

**Respuesta esperada:**
```
Los doce apóstoles fueron: Simón Pedro, Andrés, Santiago (hijo de Zebedeo), 
Juan, Felipe, Bartolomé, Tomás, Mateo, Santiago (hijo de Alfeo), Tadeo, 
Simón el Zelote y Judas Iscariote (luego reemplazado por Matías).

Referencias: Mateo 10:2-4, Marcos 3:16-19, Hechos 1:26
```

---

### 2️⃣ **Exegético** - Análisis Exegético Profundo
**Ideal para:** Estudio académico, análisis hermenéutico detallado

**Características:**
- 📚 Análisis paso a paso metodológico
- 🔍 Revisión crítica de cada fragmento
- 📖 Considera género literario y contexto
- ⛪ Compara AT y NT
- 🎓 Enfoque académico

**Ejemplo de uso:**
```bash
python3 rag_groq.py \
  --system-prompt exegetico \
  --query "¿Qué significa ser sal de la tierra?"
```

**Respuesta esperada:**
```
📚 PASAJES ANALIZADOS:
- Mateo 5:13

🔍 ANÁLISIS EXEGÉTICO:
[Análisis detallado del contexto del Sermón del Monte, 
género literario, significado cultural de la sal en el 
antiguo Medio Oriente, etc.]

✅ CONCLUSIÓN BÍBLICA:
[Síntesis fundamentada textualmente]

⚠️ LÍMITES DEL ANÁLISIS:
[Lo que no podemos determinar solo con estos fragmentos]
```

---

### 3️⃣ **Devocional** - Estilo Devocional
**Ideal para:** Aplicación práctica, reflexión espiritual personal

**Características:**
- 🙏 Énfasis en aplicación a la vida diaria
- 💡 Mensaje central y práctico
- 🌱 Invitación a la reflexión
- ❤️ Tono cálido y pastoral
- 🤔 Preguntas para meditar

**Ejemplo de uso:**
```bash
python3 rag_groq.py \
  --system-prompt devocional \
  --query "¿Qué es el amor según la Biblia?"
```

**Respuesta esperada:**
```
📖 Pasaje(s) Clave:
1 Corintios 13:4-7

💡 Mensaje Central:
[Enseñanza principal sobre el amor ágape]

🌱 Aplicación Práctica:
[Cómo aplicar este amor en nuestras relaciones diarias]

🤔 Reflexión:
¿En qué área de tu vida necesitas ejercitar más este tipo de amor?
```

---

### 4️⃣ **Histórico** - Contexto Histórico-Cultural
**Ideal para:** Entender trasfondo histórico, costumbres, geografía

**Características:**
- 🏛️ Énfasis en contexto histórico
- 🌍 Geografía y lugares bíblicos
- 👥 Cultura y costumbres antiguas
- 📜 Paralelos con historia antigua
- 🔍 Perspectiva arqueológica (cuando es relevante)

**Ejemplo de uso:**
```bash
python3 rag_groq.py \
  --system-prompt historico \
  --query "¿Qué era el Sanedrín?"
```

**Respuesta esperada:**
```
📜 Pasaje(s) en su Contexto:
[Referencias bíblicas]

🏛️ Trasfondo Histórico-Cultural:
[Explicación del Sanedrín como institución judía, 
su rol político y religioso, composición, etc.]

🔍 Análisis Textual:
[Respuesta fundamentada en el contexto histórico]

📍 Limitaciones:
[Información adicional que sería útil]
```

---

### 5️⃣ **Teológico** - Análisis Teológico Sistemático
**Ideal para:** Doctrinas, temas teológicos, teología bíblica

**Características:**
- ⛪ Enfoque en doctrinas y conceptos teológicos
- 📚 Progresión revelacional (AT → NT)
- 🔗 Conexiones entre pasajes sobre el mismo tema
- 🎓 Síntesis doctrinal
- ⚖️ Analogía de la fe

**Ejemplo de uso:**
```bash
python3 rag_groq.py \
  --system-prompt teologico \
  --query "¿Qué enseña la Biblia sobre la gracia?"
```

**Respuesta esperada:**
```
📚 Textos Relevantes:
[Lista de referencias AT y NT]

🎓 Análisis Teológico:
[Identificación del concepto de gracia en diferentes contextos]

⛪ Síntesis Doctrinal:
[Respuesta teológica fundamentada]

🔗 Conexiones Bíblicas:
[Cómo se desarrolla el tema de AT a NT]

⚖️ Consideraciones:
[Limitaciones del análisis]
```

---

## 🖥️ Uso en la Interfaz Web

1. **Inicia la aplicación:**
   ```bash
   streamlit run app_web.py
   ```

2. **En el sidebar:**
   - Selecciona el "Tipo de análisis" en el dropdown
   - Verás la descripción del prompt seleccionado
   - El checkbox "Razonamiento paso a paso":
     - **Desactivado por defecto** para "Simple" y "Devocional"
     - **Activado por defecto** para "Exegético", "Histórico" y "Teológico"

3. **Haz tu pregunta** y observa cómo cambia el estilo de respuesta

---

## 💻 Uso desde Línea de Comandos

### Listar todos los prompts disponibles:
```bash
python3 rag_groq.py --listar-prompts
```

### Usar un prompt específico:
```bash
python3 rag_groq.py \
  --system-prompt simple \
  --api-key "TU_GROQ_API_KEY" \
  --query "¿Quién fue Moisés?"
```

### Combinar con otros parámetros:
```bash
python3 rag_groq.py \
  --system-prompt devocional \
  --api-key "TU_GROQ_API_KEY" \
  --query "¿Qué es la fe?" \
  --testamento nuevo \
  --top-k 5 \
  --mostrar-fragmentos
```

---

## 🔧 Uso Programático

```python
from pathlib import Path
from rag_groq import RAGBibliaGroq
from system_prompts import list_prompts, get_prompt

# Listar prompts disponibles
prompts = list_prompts()
for key, info in prompts.items():
    print(f"{key}: {info['nombre']}")

# Usar un prompt específico
rag = RAGBibliaGroq(
    embeddings_dir=Path('rag_biblia/embeddings'),
    groq_api_key="TU_API_KEY",
    system_prompt="teologico"  # ← Seleccionar aquí
)

# Hacer consulta
respuesta = rag.consultar_rag(
    query="¿Qué es la salvación?",
    top_k=3
)
print(respuesta['respuesta'])
```

---

## 📊 Comparación de Prompts

| Aspecto | Simple | Exegético | Devocional | Histórico | Teológico |
|---------|--------|-----------|------------|-----------|-----------|
| **Longitud** | Muy corta | Larga | Media | Media-Larga | Larga |
| **Estructura** | Libre | Muy estructurado | Estructurado | Estructurado | Muy estructurado |
| **Análisis paso a paso** | ❌ | ✅ | Opcional | Opcional | ✅ |
| **Contexto histórico** | Mínimo | Sí | Básico | ✅ Énfasis | Sí |
| **Aplicación práctica** | ❌ | ❌ | ✅ Énfasis | ❌ | Opcional |
| **Enfoque académico** | ❌ | ✅ | ❌ | ✅ | ✅ |
| **Citas bíblicas** | Básicas | Detalladas | Básicas | Contextualizadas | Extensivas |
| **Ideal para** | Consultas rápidas | Estudio profundo | Devoción personal | Contexto cultural | Teología sistemática |

---

## 🎯 Recomendaciones de Uso

### Usa **Simple** cuando:
- Necesitas una respuesta rápida
- Quieres saber si un tema está en los fragmentos
- Prefieres brevedad sobre detalle
- No necesitas análisis profundo

### Usa **Exegético** cuando:
- Estás estudiando un pasaje en detalle
- Necesitas entender el contexto literario
- Quieres análisis hermenéutico
- Estás preparando una enseñanza o predicación

### Usa **Devocional** cuando:
- Buscas aplicación práctica
- Necesitas reflexión espiritual
- Quieres conectar la Escritura con tu vida
- Estás en tiempo de devoción personal

### Usa **Histórico** cuando:
- Necesitas entender costumbres antiguas
- Quieres contexto geográfico
- Buscas trasfondo cultural
- Necesitas perspectiva histórica

### Usa **Teológico** cuando:
- Estudias una doctrina específica
- Quieres ver progresión de un tema (AT→NT)
- Necesitas síntesis doctrinal
- Estás investigando teología bíblica

---

## ⚠️ Notas Importantes

1. **Chain of Thought (CoT):**
   - Se desactiva automáticamente para "Simple" y "Devocional"
   - Si lo activas manualmente en "Simple", las respuestas serán más largas
   - Útil para prompts analíticos como "Exegético" y "Teológico"

2. **Limitaciones:**
   - Todos los prompts solo usan los fragmentos proporcionados
   - Si la información no está en los fragmentos, lo indicarán
   - El modelo puede variar ligeramente según temperatura y tokens

3. **Personalización:**
   - Puedes editar `system_prompts.py` para modificar prompts existentes
   - Puedes agregar nuevos prompts al diccionario `SYSTEM_PROMPTS`
   - Recuerda mantener la estructura del diccionario

---

## 🆕 Crear un Nuevo Prompt

Para agregar tu propio estilo de prompt:

1. Edita `system_prompts.py`
2. Agrega una nueva entrada en `SYSTEM_PROMPTS`:

```python
"mi_prompt": {
    "nombre": "Mi Estilo Personalizado",
    "descripcion": "Descripción breve de tu prompt",
    "prompt": """Tu prompt completo aquí...
    
    INSTRUCCIONES:
    [Tus instrucciones específicas]
    
    FORMATO:
    [Formato deseado]
    """
}
```

3. Úsalo con:
```bash
python3 rag_groq.py --system-prompt mi_prompt --query "..."
```

---

## 📚 Más Información

- Ver el código fuente: `system_prompts.py`
- Integración CLI: `rag_groq.py`
- Interfaz web: `app_web.py`
- Documentación general: `README.md`

---

**¿Preguntas o sugerencias?** Abre un issue en el repositorio o modifica los prompts según tus necesidades.
