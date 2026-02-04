import re
import json
import argparse
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

def leer_y_extraer_info(txt_path: Path) -> Optional[Dict]:
    try:
        content = txt_path.read_text(encoding="utf-8")
        if not content: return None
        
        # Ignorar encabezado de comentarios
        if "####################" in content:
            content = content.split("############################################################")[-1].strip()
        
        lines = [l.strip() for l in content.split("\n") if l.strip()]
        if not lines: return None
        
        info_line = lines[0]
        
        # Testamento
        testamento = "Antiguo Testamento" if "Antiguo Testamento" in info_line else "Nuevo Testamento"
        
        # Extraer Libro y Capítulo
        # Buscamos el patrón: Texto El [Antiguo/Nuevo] Testamento [LIBRO] [NUM]
        match = re.search(r"Texto El (?:Antiguo|Nuevo) Testamento\s+(.*?)\s+(\d+)?\s*(?:Anterior|Siguiente|Capítulo|$)", info_line)
        if match:
            libro = match.group(1).strip()
            capitulo = int(match.group(2)) if match.group(2) else 0
        else:
            # Fallback
            libro = info_line.split("Texto")[-1].split("Anterior")[0].strip()
            libro = libro.replace("El Nuevo Testamento", "").replace("El Antiguo Testamento", "").strip()
            capitulo = 0
            
        # Limpieza de libro
        libro = libro.replace("IntraText", "").replace("Ayuda Biblia", "").strip()
        
        # Extraer Texto: Buscamos el primer versículo (normalmente "1 ")
        # Pero cuidado con libros que empiezan con número como "1 CORINTIOS"
        # Buscamos "Capítulo X" y tomamos lo que sigue
        texto_completo = " ".join(lines)
        parts = re.split(r"Capítulo\s+\d+", texto_completo)
        if len(parts) > 1:
            texto = parts[1].strip()
        else:
            # Si no dice "Capítulo", buscamos el primer versículo "1 " después de la info
            parts_v = re.split(r"\s+1\s+", texto_completo, maxsplit=1)
            if len(parts_v) > 1:
                texto = "1 " + parts_v[1].strip()
            else:
                texto = texto_completo # Fallback total
                
        # Limpiar final
        texto = re.split(r"Anterior\s+-\s+Siguiente|Copyright", texto)[0].strip()
        
        return {
            "libro": libro,
            "testamento": testamento,
            "capitulo": capitulo,
            "contenido": texto
        }
    except Exception as e:
        print(f"Error {txt_path.name}: {e}")
        return None

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--txt-dir", type=str, required=True)
    parser.add_argument("--output-dir", type=str, required=True)
    args = parser.parse_args()
    
    txt_dir = Path(args.txt_dir)
    output_dir = Path(args.output_dir)
    
    files = sorted(txt_dir.glob("__P*.txt"))
    documentos = []
    
    print(f"Analizando {len(files)} archivos...")
    
    for i, path in enumerate(files):
        info = leer_y_extraer_info(path)
        if info and info["contenido"]:
            documentos.append(info)
            if i < 5: # Debug de los primeros 5
                print(f"DEBUG: {path.name} -> {info['libro']} Cap {info['capitulo']} ({len(info['contenido'])} chars)")
        
    if not documentos:
        print("❌ Error: No se extrajo contenido.")
        return
        
    # Fragmentación
    fragmentos = []
    for doc in documentos:
        # Dividir cada 400 palabras aprox
        words = doc["contenido"].split()
        for j in range(0, len(words), 400):
            frag_text = " ".join(words[j:j+450]) # Solapamiento ligero
            fragmentos.append({
                "libro": doc["libro"],
                "testamento": doc["testamento"],
                "capitulo": doc["capitulo"],
                "contenido": frag_text
            })
            
    output_dir.mkdir(parents=True, exist_ok=True)
    with open(output_dir / "biblia_fragmentos.json", "w", encoding="utf-8") as f:
        json.dump({"fragmentos": fragmentos}, f, ensure_ascii=False, indent=2)
        
    libros_unicos = sorted(list(set(d["libro"] for d in documentos)))
    print(f"✅ Éxito: {len(documentos)} capítulos procesados.")
    print(f"✅ Libros ({len(libros_unicos)}): {', '.join(libros_unicos[:10])}...")
    print(f"✅ Total fragmentos: {len(fragmentos)}")

if __name__ == "__main__":
    main()