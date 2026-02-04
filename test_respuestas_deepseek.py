#!/usr/bin/env python3
"""
Script para probar el prompt 'simple' con las preguntas de PREGUNTAS_TEST.md
y validar que las respuestas sean similares al estilo DeepSeek (directas y concisas)
"""

import os
from pathlib import Path
from rag_groq import RAGBibliaGroq
from system_prompts import get_prompt

# Preguntas de prueba con respuestas esperadas
PREGUNTAS_TEST = [
    {
        "pregunta": "¿Cuántos hijos tuvo Abraham?",
        "respuesta_esperada": "8 hijos: Ismael (con Agar), Isaac (con Sara), y 6 hijos con Cetura",
        "referencias": "Génesis 16:15, 21:3, 25:1-2"
    },
    {
        "pregunta": "¿Cuántos días duró el diluvio según Génesis?",
        "respuesta_esperada": "40 días y 40 noches de lluvia, pero las aguas prevalecieron 150 días",
        "referencias": "Génesis 7:12, 7:24"
    },
    {
        "pregunta": "¿Cuántos años tenía Abraham cuando nació Isaac?",
        "respuesta_esperada": "100 años",
        "referencias": "Génesis 21:5"
    },
    {
        "pregunta": "¿Cuántos hermanos tenía José, el hijo de Jacob?",
        "respuesta_esperada": "11 hermanos (Jacob tuvo 12 hijos en total)",
        "referencias": "Génesis 35:22-26"
    },
    {
        "pregunta": "¿Cuántas plagas envió Dios sobre Egipto?",
        "respuesta_esperada": "10 plagas",
        "referencias": "Éxodo 7-12"
    },
    {
        "pregunta": "¿Cuántos mandamientos recibió Moisés en el Monte Sinaí?",
        "respuesta_esperada": "10 mandamientos",
        "referencias": "Éxodo 20:1-17"
    },
    {
        "pregunta": "¿Cuántos años vagó el pueblo de Israel por el desierto?",
        "respuesta_esperada": "40 años",
        "referencias": "Números 14:33-34"
    },
    {
        "pregunta": "¿Con qué arma mató David a Goliat?",
        "respuesta_esperada": "Una honda y una piedra",
        "referencias": "1 Samuel 17:49-50"
    },
    {
        "pregunta": "¿Quiénes fueron los apóstoles?",
        "respuesta_esperada": "Los 12 apóstoles: Pedro, Andrés, Santiago, Juan, Felipe, Bartolomé, Tomás, Mateo, Santiago (hijo de Alfeo), Tadeo, Simón el Zelote, Judas Iscariote",
        "referencias": "Mateo 10:2-4"
    },
    {
        "pregunta": "¿Cuántos años tenía Jesús cuando comenzó su ministerio?",
        "respuesta_esperada": "Alrededor de 30 años",
        "referencias": "Lucas 3:23"
    }
]


def analizar_respuesta(respuesta: str, esperada: str) -> dict:
    """
    Analiza si una respuesta tiene el estilo correcto (DeepSeek)
    """
    # Criterios de evaluación
    criterios = {
        "es_concisa": len(respuesta.split()) <= 100,  # Máximo ~100 palabras
        "sin_metacognicion": not any(
            phrase in respuesta.lower() 
            for phrase in ["identificar la pregunta", "revisar fragmentos", "localizar información", 
                          "basándose en", "conocimiento general", "según los fragmentos"]
        ),
        "tiene_referencias": "referencias:" in respuesta.lower() or any(
            libro in respuesta for libro in ["Génesis", "Éxodo", "Mateo", "Lucas", "Juan"]
        ),
        "es_directa": not respuesta.strip().startswith(("Para responder", "Analizando", "Revisando"))
    }
    
    # Calcular score
    score = sum(criterios.values()) / len(criterios) * 100
    
    return {
        "score": score,
        "criterios": criterios,
        "es_estilo_deepseek": score >= 75  # 75% o más de criterios cumplidos
    }


def probar_pregunta(rag, pregunta: str, respuesta_esperada: str, referencias: str):
    """
    Prueba una pregunta y analiza la respuesta
    """
    print(f"\n{'='*80}")
    print(f"❓ Pregunta: {pregunta}")
    print(f"✅ Esperado: {respuesta_esperada}")
    print(f"📚 Referencias: {referencias}")
    print(f"{'='*80}")
    
    try:
        # Hacer consulta con prompt 'simple'
        resultado = rag.consultar_rag(
            query=pregunta,
            top_k=3,
            usar_cot=False  # Sin Chain of Thought para respuestas más directas
        )
        
        respuesta = resultado['respuesta']
        
        print(f"\n🤖 Respuesta del sistema:")
        print(f"{respuesta}")
        
        # Analizar respuesta
        analisis = analizar_respuesta(respuesta, respuesta_esperada)
        
        print(f"\n📊 Análisis:")
        print(f"   Score: {analisis['score']:.1f}%")
        print(f"   Estilo DeepSeek: {'✅ SÍ' if analisis['es_estilo_deepseek'] else '❌ NO'}")
        print(f"\n   Criterios:")
        for criterio, cumple in analisis['criterios'].items():
            print(f"      {'✅' if cumple else '❌'} {criterio}")
        
        return analisis
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return None


def main():
    print("="*80)
    print("🧪 TEST: Validación de Respuestas Estilo DeepSeek")
    print("="*80)
    print("\nEste script prueba que el prompt 'simple' genere respuestas")
    print("directas y concisas, similares al estilo de DeepSeek.\n")
    
    # Verificar API key
    api_key = os.environ.get('GROQ_API_KEY')
    if not api_key:
        print("❌ Error: Se requiere GROQ_API_KEY")
        print("   Configura: export GROQ_API_KEY=tu_api_key")
        return 1
    
    # Verificar embeddings
    embeddings_dir = Path('rag_biblia/embeddings')
    if not embeddings_dir.exists():
        print(f"❌ Error: No se encontró el directorio {embeddings_dir}")
        return 1
    
    # Inicializar RAG con prompt 'simple'
    print("🔄 Inicializando sistema RAG con prompt 'simple'...")
    rag = RAGBibliaGroq(
        embeddings_dir=embeddings_dir,
        groq_api_key=api_key,
        system_prompt="simple"  # ← Prompt estilo DeepSeek
    )
    
    # Probar preguntas
    resultados = []
    for test in PREGUNTAS_TEST:
        analisis = probar_pregunta(
            rag, 
            test["pregunta"], 
            test["respuesta_esperada"],
            test["referencias"]
        )
        if analisis:
            resultados.append({
                "pregunta": test["pregunta"],
                "analisis": analisis
            })
        
        # Pausa para no saturar la API
        import time
        time.sleep(2)
    
    # Resumen final
    print("\n" + "="*80)
    print("📊 RESUMEN FINAL")
    print("="*80)
    
    if resultados:
        score_promedio = sum(r["analisis"]["score"] for r in resultados) / len(resultados)
        aprobadas = sum(1 for r in resultados if r["analisis"]["es_estilo_deepseek"])
        
        print(f"\nPreguntas probadas: {len(resultados)}")
        print(f"Score promedio: {score_promedio:.1f}%")
        print(f"Estilo DeepSeek: {aprobadas}/{len(resultados)} ({aprobadas/len(resultados)*100:.1f}%)")
        
        if score_promedio >= 75:
            print("\n✅ APROBADO: El prompt 'simple' genera respuestas estilo DeepSeek")
        else:
            print("\n⚠️  MEJORABLE: El prompt necesita ajustes para ser más conciso")
            print("\nSugerencias:")
            print("- Reducir longitud de respuestas")
            print("- Eliminar frases metacognitivas")
            print("- Ir directo al punto")
    
    print("\n" + "="*80)


if __name__ == "__main__":
    main()
