import requests
from bs4 import BeautifulSoup
import re
import os
import json

URL = "https://www.vatican.va/archive/compendium_ccc/documents/archive_2005_compendium-ccc_sp.html"
OUTPUT_DIR = "sources/dogma/compendio"
os.makedirs(OUTPUT_DIR, exist_ok=True)

def main():
    print(f"Descargando Compendio desde {URL}...")
    response = requests.get(URL)
    response.encoding = response.apparent_encoding
    soup = BeautifulSoup(response.content, "html.parser")
    
    # Limpiar
    for s in soup(["script", "style"]): s.decompose()
    
    # Extraer texto preservando saltos de línea para facilitar regex
    text = soup.get_text(separator="\n")
    lines = text.split("\n")
    
    questions = {}
    current_q = None
    current_content = []
    
    # Regex para detectar inicio de pregunta: "31. ¿Por qué...?"
    q_regex = re.compile(r'^(\d+)\.\s+(¿.*?\?)')
    
    for line in lines:
        line = line.strip()
        if not line: continue
        
        match = q_regex.match(line)
        if match:
            # Guardar anterior
            if current_q:
                questions[current_q] = " ".join(current_content)
            
            current_q = match.group(1)
            # El contenido inicial es la pregunta misma
            current_content = [match.group(2)]
        else:
            if current_q:
                current_content.append(line)
                
    # Guardar último
    if current_q:
        questions[current_q] = " ".join(current_content)
        
    output_file = os.path.join(OUTPUT_DIR, "compendio_completo.json")
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(questions, f, ensure_ascii=False, indent=2)
        
    print(f"Finalizado. Se han extraído {len(questions)} preguntas.")

if __name__ == "__main__":
    main()