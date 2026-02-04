import requests
from bs4 import BeautifulSoup
import re
import os
import time
from urllib.parse import urljoin, urlparse

BASE_URL = "https://www.vatican.va/archive/catechism_sp/"
INDEX_URL = BASE_URL + "index_sp.html"
OUTPUT_DIR = "sources/dogma/catecismo"

os.makedirs(OUTPUT_DIR, exist_ok=True)

def get_links():
    print(f"Buscando enlaces en {INDEX_URL}...")
    response = requests.get(INDEX_URL)
    soup = BeautifulSoup(response.content, "html.parser")
    links = set()
    for a in soup.find_all("a", href=True):
        href = a["href"]
        if "_sp.html" in href and "index" not in href:
            full_url = urljoin(BASE_URL, href)
            # Quitar anclas
            clean_url = full_url.split('#')[0]
            links.add(clean_url)
    return sorted(list(links))

def parse_page(url):
    print(f"Procesando {url}...")
    try:
        response = requests.get(url)
        response.encoding = response.apparent_encoding
        soup = BeautifulSoup(response.content, "html.parser")
        
        for s in soup(["script", "style"]): s.decompose()
        
        # Usamos un separador claro para los saltos de línea
        text = "\n" + soup.get_text(separator="\n") + "\n"
        
        # Buscamos numerales: Salto de línea + espacio opcional + 1-4 dígitos + espacio + Letra mayúscula o símbolo
        # Esto evita años (1992.) si no están al inicio de un párrafo o sección.
        # Las entradas de la Biblia suelen ser [Libro Cap,Vers] o similar.
        # En el CEC, los numerales suelen ser bolds o simplemente texto al inicio.
        paras = re.split(r'\n\s*(\d{1,4})\s+', text)
        
        extracted = []
        # El primer elemento es basura antes del primer numeral
        for i in range(1, len(paras), 2):
            num = paras[i]
            content = paras[i+1].replace("\n", " ").strip()
            # Limpiar rastro de numerales pegados
            content = re.sub(r'\s+', ' ', content)
            if len(content) > 10: # Evitar falsos positivos
                extracted.append({"num": num, "text": content})
                
        return extracted
    except Exception as e:
        print(f"Error en {url}: {e}")
        return []

def main():
    links = get_links()
    print(f"Encontrados {len(links)} secciones únicas.")
    
    all_content = {}
    
    for link in links:
        paras = parse_page(link)
        for p in paras:
            num = p["num"]
            # En el CEC, a veces un numeral se corta entre páginas. 
            # Si ya existe, lo concatenamos si el nuevo texto parece continuación.
            if num in all_content:
                if len(p["text"]) > len(all_content[num]):
                    all_content[num] = p["text"]
            else:
                all_content[num] = p["text"]
        time.sleep(0.5)
    
    # Guardar JSON
    output_file = os.path.join(OUTPUT_DIR, "catecismo_completo.json")
    import json
    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(all_content, f, ensure_ascii=False, indent=2)
    
    # Ordenar numerales para ver cuántos tenemos al final
    nums = [int(n) for n in all_content.keys() if n.isdigit()]
    if nums:
        print(f"Finalizado. Numerales extraídos: {len(all_content)}. Rango: {min(nums)} - {max(nums)}")
    else:
        print("No se extrajeron numerales.")

if __name__ == "__main__":
    main()