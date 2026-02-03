import json
import requests
from bs4 import BeautifulSoup
import re
import os
import time
import json
from urllib.parse import urljoin

# Base URL for the Code of Canon Law (Spanish)
BASE_URL = "https://www.vatican.va/archive/cod-iuris-canonici/cic_index_sp.html"
ROOT_URL = "https://www.vatican.va/archive/cod-iuris-canonici/"
OUTPUT_DIR = "sources/dogma/canonico"

os.makedirs(OUTPUT_DIR, exist_ok=True)

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

def get_links_recursive(url, depth=1, max_depth=2, visited=None):
    """
    Recursively finds links to the different books/sections.
    """
    if visited is None:
        visited = set()
    
    if url in visited or depth > max_depth:
        return []
    
    visited.add(url)
    print(f"Buscando enlaces en {url} (nivel {depth})...")
    
    found_links = set()
    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.encoding = response.apparent_encoding
        soup = BeautifulSoup(response.content, "html.parser")
        
        for a in soup.find_all("a", href=True):
            href = a["href"]
            # relevant links: .html, not high-level indexes
            if ".html" in href and "index" not in href and "htrd" not in href:
                full_url = urljoin(url, href)
                if full_url not in found_links:
                    found_links.add(full_url)
                    # For index page, we definitely want to dive deeper
                    if depth < max_depth:
                        sub_links = get_links_recursive(full_url, depth + 1, max_depth, visited)
                        found_links.update(sub_links)
                        
        return sorted(list(found_links))
    except Exception as e:
        print(f"Error obteniendo enlaces en {url}: {e}")
        return []

def parse_canon_page(url):
    """
    Parses a page containing Canons and extracts number and text.
    """
    print(f"Procesando {url}...")
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.encoding = response.apparent_encoding
        soup = BeautifulSoup(response.content, "html.parser")
        
        # Specific cleaning for Vatican pages
        # Decompose elements that are definitely not content
        for tag in soup(['script', 'style', 'nav', 'header', 'footer', 'head', 'title']):
            tag.decompose()
            
        # Common vatican footer text to ignore
        footer_keywords = ["Copyright", "Dicasterium pro Communicatione", "Libreria Editrice Vaticana", "Santa Sede"]
        
        # Get content container - usually a single table or div
        # Most of the text is inside <p> or just direct text in the body
        text = soup.get_text(separator="\n")
        
        # Basic cleanup: remove the bottom part if it contains the footer keywords
        for keyword in footer_keywords:
            if keyword in text:
                text = text.split(keyword)[0]
        
        extracted = []
        
        # Regex to find Canons: Start with optional newline/start, then "Can." or "Canon", then number
        # We allow for some variation in spaces
        pattern = r'(?:\n|^)\s*(?:Can\.|Canon)\s+(\d{1,4})'
        
        matches = list(re.finditer(pattern, text))
        
        for i in range(len(matches)):
            match = matches[i]
            canon_num = match.group(1)
            start_pos = match.end()
            
            # End pos is start of next match or end of string
            if i + 1 < len(matches):
                end_pos = matches[i+1].start()
            else:
                end_pos = len(text)
                
            content = text[start_pos:end_pos].strip()
            
            # Clean content: remove multiple spaces, handle § character
            content = re.sub(r'\n+', '\n', content) # Keep single newlines for paragraphs
            content = re.sub(r'[ \t]+', ' ', content)
            
            # Filter: ignore if text is extremely short (likely a navigation fragment)
            if len(content) > 10:
                extracted.append({"num": canon_num, "text": content})
                
        if not extracted:
             # Try a fallback if no "Can." matches found (sometimes pages are structured differently)
             # But for CIC sp, "Can." is standard.
             print(f"   ⚠️ No se detectaron cánones.")
        else:
            print(f"   ✅ {len(extracted)} cánones extraídos.")
            
        return extracted
        
    except Exception as e:
        print(f"Error procesando {url}: {e}")
        return []

def main():
    start_time = time.time()
    
    # 1. Get List of Books
    links = get_links_recursive(BASE_URL)
    
    if not links:
        print("No se encontraron enlaces para procesar.")
        return

    # 2. Iterate and Parse
    all_canons = {}
    
    for i, link in enumerate(links):
        print(f"[{i+1}/{len(links)}] ", end="")
        canons = parse_canon_page(link)
        for c in canons:
            num = c["num"]
            # If we have multiple paragraphs for same canon (rare across pages), join them
            if num in all_canons:
                if len(c["text"]) > len(all_canons[num]):
                    all_canons[num] = c["text"] # Take the more complete one
            else:
                all_canons[num] = c["text"]
                     
        time.sleep(0.3)
        
    # 3. Validation
    try:
        unique_nums = sorted([int(k) for k in all_canons.keys() if k.isdigit()])
        count = len(unique_nums)
        
        print("-" * 50)
        print(f"REPORTE FIN DE PROCESAMIENTO:")
        print(f"Total Cánones extraídos: {count}")
        if count > 0:
            print(f"Rango detectado: {unique_nums[0]} - {unique_nums[-1]}")
            
            expected_total = 1752 # Official CIC has 1752 canons
            coverage = (count / expected_total) * 100
            print(f"Cobertura estimada: {coverage:.2f}% ({count}/{expected_total})")

            # Check for gaps
            expected = range(unique_nums[0], unique_nums[-1] + 1)
            missing = [n for n in expected if n not in unique_nums]
            if missing:
                print(f"⚠️ Faltan {len(missing)} números en el rango.")
                if len(missing) < 30:
                    print(f"Números faltantes: {missing}")
                else:
                    print(f"Primeros 20 faltantes: {missing[:20]}...")

        # 4. Save
        output_file = os.path.join(OUTPUT_DIR, "codigo_canonico.json")
        with open(output_file, "w", encoding="utf-8") as f:
            json.dump(all_canons, f, ensure_ascii=False, indent=2)
            
        print(f"\nArchivo guardado en: {output_file} ({os.path.getsize(output_file)//1024} KB)")
        print(f"Tiempo total: {int(time.time() - start_time)} segundos.")

    except Exception as e:
        print(f"Error en validación final: {e}")

if __name__ == "__main__":
    main()
