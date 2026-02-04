#!/usr/bin/env python3
"""
Batería de pruebas para el sistema RAG de la Biblia
Preguntas específicas con respuestas verificables
"""

import json
from pathlib import Path
from datetime import datetime


# Batería de preguntas con respuestas verificables
PREGUNTAS_TEST = [
    # ANTIGUO TESTAMENTO - Génesis
    {
        "id": 1,
        "pregunta": "¿Cuántos hijos tuvo Abraham?",
        "respuesta_esperada": "8 hijos: Ismael (con Agar), Isaac (con Sara), y 6 hijos con Cetura (Zimrán, Jocsán, Medán, Madián, Isbac y Súaj)",
        "categoria": "Antiguo Testamento",
        "libro": "Génesis",
        "capitulos": [16, 21, 25],
        "testamento": "Antiguo Testamento",
        "dificultad": "media"
    },
    {
        "id": 2,
        "pregunta": "¿Cuántos días duró el diluvio según Génesis?",
        "respuesta_esperada": "40 días y 40 noches de lluvia, pero las aguas prevalecieron 150 días",
        "categoria": "Antiguo Testamento",
        "libro": "Génesis",
        "capitulos": [7, 8],
        "testamento": "Antiguo Testamento",
        "dificultad": "facil"
    },
    {
        "id": 3,
        "pregunta": "¿Cuántos años tenía Abraham cuando nació Isaac?",
        "respuesta_esperada": "100 años",
        "categoria": "Antiguo Testamento",
        "libro": "Génesis",
        "capitulos": [21],
        "testamento": "Antiguo Testamento",
        "dificultad": "facil"
    },
    {
        "id": 4,
        "pregunta": "¿Cuántos hermanos tenía José, el hijo de Jacob?",
        "respuesta_esperada": "11 hermanos (Jacob tuvo 12 hijos en total)",
        "categoria": "Antiguo Testamento",
        "libro": "Génesis",
        "capitulos": [35, 37],
        "testamento": "Antiguo Testamento",
        "dificultad": "media"
    },
    
    # ANTIGUO TESTAMENTO - Éxodo
    {
        "id": 5,
        "pregunta": "¿Cuántas plagas envió Dios sobre Egipto?",
        "respuesta_esperada": "10 plagas",
        "categoria": "Antiguo Testamento",
        "libro": "Éxodo",
        "capitulos": [7, 8, 9, 10, 11, 12],
        "testamento": "Antiguo Testamento",
        "dificultad": "facil"
    },
    {
        "id": 6,
        "pregunta": "¿Cuántos mandamientos recibió Moisés en el Monte Sinaí?",
        "respuesta_esperada": "10 mandamientos",
        "categoria": "Antiguo Testamento",
        "libro": "Éxodo",
        "capitulos": [20],
        "testamento": "Antiguo Testamento",
        "dificultad": "muy_facil"
    },
    {
        "id": 7,
        "pregunta": "¿Cuántos años vagó el pueblo de Israel por el desierto?",
        "respuesta_esperada": "40 años",
        "categoria": "Antiguo Testamento",
        "libro": "Números",
        "capitulos": [14, 32],
        "testamento": "Antiguo Testamento",
        "dificultad": "facil"
    },
    
    # ANTIGUO TESTAMENTO - Otros libros
    {
        "id": 8,
        "pregunta": "¿Con qué arma mató David a Goliat?",
        "respuesta_esperada": "Una honda y una piedra",
        "categoria": "Antiguo Testamento",
        "libro": "1 Samuel",
        "capitulos": [17],
        "testamento": "Antiguo Testamento",
        "dificultad": "facil"
    },
    {
        "id": 9,
        "pregunta": "¿Cuántos salmos hay en el libro de los Salmos?",
        "respuesta_esperada": "150 salmos",
        "categoria": "Antiguo Testamento",
        "libro": "Salmos",
        "capitulos": [150],
        "testamento": "Antiguo Testamento",
        "dificultad": "media"
    },
    {
        "id": 10,
        "pregunta": "¿Cuántas esposas tuvo el rey Salomón?",
        "respuesta_esperada": "700 esposas y 300 concubinas",
        "categoria": "Antiguo Testamento",
        "libro": "1 Reyes",
        "capitulos": [11],
        "testamento": "Antiguo Testamento",
        "dificultad": "dificil"
    },
    
    # NUEVO TESTAMENTO - Evangelios
    {
        "id": 11,
        "pregunta": "¿Cuántos apóstoles eligió Jesús?",
        "respuesta_esperada": "12 apóstoles",
        "categoria": "Nuevo Testamento",
        "libro": "Evangelios",
        "capitulos": [10, 3, 6],
        "testamento": "Nuevo Testamento",
        "dificultad": "muy_facil"
    },
    {
        "id": 12,
        "pregunta": "¿Cuántas veces negó Pedro a Jesús?",
        "respuesta_esperada": "3 veces",
        "categoria": "Nuevo Testamento",
        "libro": "Evangelios",
        "capitulos": [26, 14, 22, 18],
        "testamento": "Nuevo Testamento",
        "dificultad": "facil"
    },
    {
        "id": 13,
        "pregunta": "¿Cuántos días ayunó Jesús en el desierto?",
        "respuesta_esperada": "40 días y 40 noches",
        "categoria": "Nuevo Testamento",
        "libro": "Mateo",
        "capitulos": [4],
        "testamento": "Nuevo Testamento",
        "dificultad": "facil"
    },
    {
        "id": 14,
        "pregunta": "¿Cuántos panes y peces usó Jesús para alimentar a cinco mil personas?",
        "respuesta_esperada": "5 panes y 2 peces",
        "categoria": "Nuevo Testamento",
        "libro": "Evangelios",
        "capitulos": [14, 6, 9, 6],
        "testamento": "Nuevo Testamento",
        "dificultad": "facil"
    },
    {
        "id": 15,
        "pregunta": "¿Cuántas monedas de plata recibió Judas por traicionar a Jesús?",
        "respuesta_esperada": "30 monedas de plata",
        "categoria": "Nuevo Testamento",
        "libro": "Mateo",
        "capitulos": [26],
        "testamento": "Nuevo Testamento",
        "dificultad": "media"
    },
    {
        "id": 16,
        "pregunta": "¿Cuántos días después de su muerte resucitó Jesús?",
        "respuesta_esperada": "Al tercer día",
        "categoria": "Nuevo Testamento",
        "libro": "Evangelios",
        "capitulos": [28, 16, 24, 20],
        "testamento": "Nuevo Testamento",
        "dificultad": "muy_facil"
    },
    {
        "id": 17,
        "pregunta": "¿En qué ciudad nació Jesús?",
        "respuesta_esperada": "Belén",
        "categoria": "Nuevo Testamento",
        "libro": "Mateo/Lucas",
        "capitulos": [2],
        "testamento": "Nuevo Testamento",
        "dificultad": "muy_facil"
    },
    
    # NUEVO TESTAMENTO - Hechos y Epístolas
    {
        "id": 18,
        "pregunta": "¿Cuántos evangelios hay en el Nuevo Testamento?",
        "respuesta_esperada": "4 evangelios: Mateo, Marcos, Lucas y Juan",
        "categoria": "Nuevo Testamento",
        "libro": "Nuevo Testamento",
        "capitulos": [],
        "testamento": "Nuevo Testamento",
        "dificultad": "muy_facil"
    },
    {
        "id": 19,
        "pregunta": "¿Cuántos días estuvo Jesús en la tierra después de su resurrección antes de ascender al cielo?",
        "respuesta_esperada": "40 días",
        "categoria": "Nuevo Testamento",
        "libro": "Hechos",
        "capitulos": [1],
        "testamento": "Nuevo Testamento",
        "dificultad": "media"
    },
    {
        "id": 20,
        "pregunta": "¿Qué apóstol escribió más epístolas en el Nuevo Testamento?",
        "respuesta_esperada": "Pablo (13 o 14 epístolas, dependiendo si se cuenta Hebreos)",
        "categoria": "Nuevo Testamento",
        "libro": "Epístolas",
        "capitulos": [],
        "testamento": "Nuevo Testamento",
        "dificultad": "media"
    },
    
    # PREGUNTAS TRANSVERSALES
    {
        "id": 21,
        "pregunta": "¿Quién fue el primer rey de Israel?",
        "respuesta_esperada": "Saúl",
        "categoria": "Antiguo Testamento",
        "libro": "1 Samuel",
        "capitulos": [10],
        "testamento": "Antiguo Testamento",
        "dificultad": "facil"
    },
    {
        "id": 22,
        "pregunta": "¿Quién fue tragado por un gran pez?",
        "respuesta_esperada": "Jonás",
        "categoria": "Antiguo Testamento",
        "libro": "Jonás",
        "capitulos": [1, 2],
        "testamento": "Antiguo Testamento",
        "dificultad": "facil"
    },
    {
        "id": 23,
        "pregunta": "¿Cuál es el mandamiento más importante según Jesús?",
        "respuesta_esperada": "Amar a Dios con todo el corazón y amar al prójimo como a uno mismo",
        "categoria": "Nuevo Testamento",
        "libro": "Evangelios",
        "capitulos": [22, 12],
        "testamento": "Nuevo Testamento",
        "dificultad": "facil"
    },
    {
        "id": 24,
        "pregunta": "¿Quién fue el sucesor de Moisés?",
        "respuesta_esperada": "Josué",
        "categoria": "Antiguo Testamento",
        "libro": "Josué/Deuteronomio",
        "capitulos": [1, 34],
        "testamento": "Antiguo Testamento",
        "dificultad": "facil"
    },
    {
        "id": 25,
        "pregunta": "¿Cuántos libros tiene la Biblia en total?",
        "respuesta_esperada": "66 libros en la versión protestante (39 AT + 27 NT), o 73 en la versión católica",
        "categoria": "General",
        "libro": "General",
        "capitulos": [],
        "testamento": "Ambos",
        "dificultad": "media"
    }
]


def guardar_preguntas(archivo: Path = Path("pruebas_biblia.json")):
    """Guarda las preguntas en un archivo JSON"""
    datos = {
        "metadata": {
            "total_preguntas": len(PREGUNTAS_TEST),
            "fecha_creacion": datetime.now().isoformat(),
            "version": "1.0",
            "descripcion": "Batería de pruebas para sistema RAG de la Biblia"
        },
        "preguntas": PREGUNTAS_TEST
    }
    
    with open(archivo, 'w', encoding='utf-8') as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)
    
    print(f"✅ {len(PREGUNTAS_TEST)} preguntas guardadas en {archivo}")


def mostrar_estadisticas():
    """Muestra estadísticas de las preguntas"""
    print("="*80)
    print("BATERÍA DE PREGUNTAS PARA PROBAR EL RAG")
    print("="*80)
    print()
    
    # Por testamento
    antiguo = sum(1 for p in PREGUNTAS_TEST if p['testamento'] == 'Antiguo Testamento')
    nuevo = sum(1 for p in PREGUNTAS_TEST if p['testamento'] == 'Nuevo Testamento')
    ambos = sum(1 for p in PREGUNTAS_TEST if p['testamento'] == 'Ambos')
    
    print(f"📊 Total de preguntas: {len(PREGUNTAS_TEST)}")
    print(f"   • Antiguo Testamento: {antiguo}")
    print(f"   • Nuevo Testamento: {nuevo}")
    print(f"   • Ambos/General: {ambos}")
    print()
    
    # Por dificultad
    from collections import Counter
    dificultades = Counter(p['dificultad'] for p in PREGUNTAS_TEST)
    print("📊 Por dificultad:")
    for dif, count in sorted(dificultades.items()):
        print(f"   • {dif}: {count}")
    print()
    
    # Por categoría
    categorias = Counter(p['categoria'] for p in PREGUNTAS_TEST)
    print("📊 Por categoría:")
    for cat, count in sorted(categorias.items()):
        print(f"   • {cat}: {count}")
    print()
    
    print("="*80)
    print("EJEMPLOS DE PREGUNTAS:")
    print("="*80)
    print()
    
    for i, pregunta in enumerate(PREGUNTAS_TEST[:5], 1):
        print(f"{i}. {pregunta['pregunta']}")
        print(f"   Respuesta esperada: {pregunta['respuesta_esperada']}")
        print(f"   Dificultad: {pregunta['dificultad']}")
        print()


def generar_lista_markdown(archivo: Path = Path("PREGUNTAS_TEST.md")):
    """Genera un archivo Markdown con todas las preguntas"""
    content = """# 📋 Batería de Preguntas para Probar el RAG de la Biblia

Este documento contiene preguntas específicas con respuestas verificables para probar el sistema RAG.

## 📊 Estadísticas

"""
    
    # Estadísticas
    antiguo = sum(1 for p in PREGUNTAS_TEST if p['testamento'] == 'Antiguo Testamento')
    nuevo = sum(1 for p in PREGUNTAS_TEST if p['testamento'] == 'Nuevo Testamento')
    
    content += f"- **Total de preguntas:** {len(PREGUNTAS_TEST)}\n"
    content += f"- **Antiguo Testamento:** {antiguo}\n"
    content += f"- **Nuevo Testamento:** {nuevo}\n\n"
    
    content += "---\n\n"
    
    # Agrupar por testamento
    at_preguntas = [p for p in PREGUNTAS_TEST if p['testamento'] == 'Antiguo Testamento']
    nt_preguntas = [p for p in PREGUNTAS_TEST if p['testamento'] == 'Nuevo Testamento']
    gen_preguntas = [p for p in PREGUNTAS_TEST if p['testamento'] not in ['Antiguo Testamento', 'Nuevo Testamento']]
    
    # Antiguo Testamento
    content += "## 📜 Antiguo Testamento\n\n"
    for p in at_preguntas:
        content += f"### {p['id']}. {p['pregunta']}\n\n"
        content += f"**Respuesta esperada:** {p['respuesta_esperada']}\n\n"
        content += f"- **Libro:** {p['libro']}\n"
        content += f"- **Dificultad:** {p['dificultad']}\n\n"
    
    # Nuevo Testamento
    content += "---\n\n"
    content += "## ✝️ Nuevo Testamento\n\n"
    for p in nt_preguntas:
        content += f"### {p['id']}. {p['pregunta']}\n\n"
        content += f"**Respuesta esperada:** {p['respuesta_esperada']}\n\n"
        content += f"- **Libro:** {p['libro']}\n"
        content += f"- **Dificultad:** {p['dificultad']}\n\n"
    
    # General
    if gen_preguntas:
        content += "---\n\n"
        content += "## 📖 General\n\n"
        for p in gen_preguntas:
            content += f"### {p['id']}. {p['pregunta']}\n\n"
            content += f"**Respuesta esperada:** {p['respuesta_esperada']}\n\n"
            content += f"- **Dificultad:** {p['dificultad']}\n\n"
    
    content += """---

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
"""
    
    with open(archivo, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(f"✅ Lista generada en {archivo}")


def main():
    print()
    mostrar_estadisticas()
    
    # Guardar en JSON
    guardar_preguntas()
    
    # Generar Markdown
    generar_lista_markdown()
    
    print()
    print("="*80)
    print("📝 ARCHIVOS GENERADOS:")
    print("="*80)
    print("1. pruebas_biblia.json - Formato JSON para automatización")
    print("2. PREGUNTAS_TEST.md - Formato Markdown legible")
    print()
    print("💡 Usa estas preguntas para:")
    print("   • Probar el sistema RAG")
    print("   • Verificar la calidad de las respuestas")
    print("   • Evaluar la precisión del retrieval")
    print("   • Comparar diferentes configuraciones")
    print()


if __name__ == "__main__":
    main()
