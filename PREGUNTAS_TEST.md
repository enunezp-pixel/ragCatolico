# 📋 Batería de Preguntas para Probar el RAG de la Biblia

Este documento contiene preguntas específicas con respuestas verificables para probar el sistema RAG.

## 📊 Estadísticas

- **Total de preguntas:** 25
- **Antiguo Testamento:** 13
- **Nuevo Testamento:** 11

---

## 📜 Antiguo Testamento

### 1. ¿Cuántos hijos tuvo Abraham?

**Respuesta esperada:** 8 hijos: Ismael (con Agar), Isaac (con Sara), y 6 hijos con Cetura (Zimrán, Jocsán, Medán, Madián, Isbac y Súaj)

- **Libro:** Génesis
- **Dificultad:** media

### 2. ¿Cuántos días duró el diluvio según Génesis?

**Respuesta esperada:** 40 días y 40 noches de lluvia, pero las aguas prevalecieron 150 días

- **Libro:** Génesis
- **Dificultad:** facil

### 3. ¿Cuántos años tenía Abraham cuando nació Isaac?

**Respuesta esperada:** 100 años

- **Libro:** Génesis
- **Dificultad:** facil

### 4. ¿Cuántos hermanos tenía José, el hijo de Jacob?

**Respuesta esperada:** 11 hermanos (Jacob tuvo 12 hijos en total)

- **Libro:** Génesis
- **Dificultad:** media

### 5. ¿Cuántas plagas envió Dios sobre Egipto?

**Respuesta esperada:** 10 plagas

- **Libro:** Éxodo
- **Dificultad:** facil

### 6. ¿Cuántos mandamientos recibió Moisés en el Monte Sinaí?

**Respuesta esperada:** 10 mandamientos

- **Libro:** Éxodo
- **Dificultad:** muy_facil

### 7. ¿Cuántos años vagó el pueblo de Israel por el desierto?

**Respuesta esperada:** 40 años

- **Libro:** Números
- **Dificultad:** facil

### 8. ¿Con qué arma mató David a Goliat?

**Respuesta esperada:** Una honda y una piedra

- **Libro:** 1 Samuel
- **Dificultad:** facil

### 9. ¿Cuántos salmos hay en el libro de los Salmos?

**Respuesta esperada:** 150 salmos

- **Libro:** Salmos
- **Dificultad:** media

### 10. ¿Cuántas esposas tuvo el rey Salomón?

**Respuesta esperada:** 700 esposas y 300 concubinas

- **Libro:** 1 Reyes
- **Dificultad:** dificil

### 21. ¿Quién fue el primer rey de Israel?

**Respuesta esperada:** Saúl

- **Libro:** 1 Samuel
- **Dificultad:** facil

### 22. ¿Quién fue tragado por un gran pez?

**Respuesta esperada:** Jonás

- **Libro:** Jonás
- **Dificultad:** facil

### 24. ¿Quién fue el sucesor de Moisés?

**Respuesta esperada:** Josué

- **Libro:** Josué/Deuteronomio
- **Dificultad:** facil

---

## ✝️ Nuevo Testamento

### 11. ¿Cuántos apóstoles eligió Jesús?

**Respuesta esperada:** 12 apóstoles

- **Libro:** Evangelios
- **Dificultad:** muy_facil

### 12. ¿Cuántas veces negó Pedro a Jesús?

**Respuesta esperada:** 3 veces

- **Libro:** Evangelios
- **Dificultad:** facil

### 13. ¿Cuántos días ayunó Jesús en el desierto?

**Respuesta esperada:** 40 días y 40 noches

- **Libro:** Mateo
- **Dificultad:** facil

### 14. ¿Cuántos panes y peces usó Jesús para alimentar a cinco mil personas?

**Respuesta esperada:** 5 panes y 2 peces

- **Libro:** Evangelios
- **Dificultad:** facil

### 15. ¿Cuántas monedas de plata recibió Judas por traicionar a Jesús?

**Respuesta esperada:** 30 monedas de plata

- **Libro:** Mateo
- **Dificultad:** media

### 16. ¿Cuántos días después de su muerte resucitó Jesús?

**Respuesta esperada:** Al tercer día

- **Libro:** Evangelios
- **Dificultad:** muy_facil

### 17. ¿En qué ciudad nació Jesús?

**Respuesta esperada:** Belén

- **Libro:** Mateo/Lucas
- **Dificultad:** muy_facil

### 18. ¿Cuántos evangelios hay en el Nuevo Testamento?

**Respuesta esperada:** 4 evangelios: Mateo, Marcos, Lucas y Juan

- **Libro:** Nuevo Testamento
- **Dificultad:** muy_facil

### 19. ¿Cuántos días estuvo Jesús en la tierra después de su resurrección antes de ascender al cielo?

**Respuesta esperada:** 40 días

- **Libro:** Hechos
- **Dificultad:** media

### 20. ¿Qué apóstol escribió más epístolas en el Nuevo Testamento?

**Respuesta esperada:** Pablo (13 o 14 epístolas, dependiendo si se cuenta Hebreos)

- **Libro:** Epístolas
- **Dificultad:** media

### 23. ¿Cuál es el mandamiento más importante según Jesús?

**Respuesta esperada:** Amar a Dios con todo el corazón y amar al prójimo como a uno mismo

- **Libro:** Evangelios
- **Dificultad:** facil

---

## 📖 General

### 25. ¿Cuántos libros tiene la Biblia en total?

**Respuesta esperada:** 66 libros en la versión protestante (39 AT + 27 NT), o 73 en la versión católica

- **Dificultad:** media

---

## 🧪 Cómo Usar Estas Preguntas

1. **En la interfaz web:** Copia y pega cada pregunta en el chat
2. **En el CLI:** Usa `python3 rag_groq.py --query "pregunta"`
3. **Verifica:** Compara la respuesta con la "respuesta esperada"

## ✅ Criterios de Evaluación

- ✅ **Correcta:** La respuesta incluye la información exacta esperada
- ⚠️ **Parcial:** La respuesta es correcta pero incompleta
- ❌ **Incorrecta:** La respuesta no coincide con la esperada
- ⚡ **Fuera de contexto:** No encontró fragmentos relevantes

## 📝 Notas

- Algunas respuestas pueden variar según la traducción de la Biblia
- El RAG debe citar las fuentes correctas (libro y capítulo)
- Las preguntas están ordenadas por testamento y dificultad
