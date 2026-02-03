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
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"(rendered as KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
}

def get_links(url):
    """
    Finds links to the different books/sections from the main index.
    Targets links in the 'esp/documents/' directory which are the Spanish versions.
    """
    print(f"Buscando enlaces en {url}...")
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.encoding = response.apparent_encoding
        soup = BeautifulSoup(response.content, "html.parser")
        
        links = set()
        
        # Strategy: The index page links to sections.
        # Most Spanish links are inside 'esp/documents/' and end with '_sp.html'
        for a in soup.find_all("a", href=True):
            href = a["href"]
            # Filter: must be .html and preferably contain _sp.html or be in esp/
            if ".html" in href and ("_sp.html" in href or "esp/documents/" in href):
                if "htrd" in href or "index" in href:
                    continue
                full_url = urljkÚ[Š\›™YŠCBˆ[šÜË˜Y
[İ\›
CBˆBˆÛÜYÛ[šÜÈHÛÜY
\İ
[šÜÊJCBˆš[
ˆ‘[˜ÛÛ˜YÜÈÛ[ŠÛÜYÛ[šÜÊ_H[›XÙ\È°è[YÜÈ[ˆ\Üpì[ÛˆŠCBˆ™]\›ˆÛÜYÛ[šÜÃBˆ^Ù\^Ù\[Ûˆ\ÈNƒBˆš[
ˆ‘\œ›ÜˆØ[šY[™È[™XÙNˆÙ_HŠCBˆ™]\›ˆ×CBƒB™Yˆ\œÙWØØ[›Û—ÜYÙJ\›
NƒBˆˆˆƒBˆ\œÙ\ÈHYÙHÛÛZ[š[™ÈØ[›ÛœÈ[™^˜XİÈ[X™\ˆ[™^ƒBˆˆˆƒBˆš[
ˆ”›ØÙ\Ø[™Èİ\›K‹‹ˆŠCBˆNƒBˆ™\ÜÛœÙHH™\]Y\İË™Ù]
\›XY\œÏRPQT”Ë[Y[İ]LMJCBˆ™\ÜÛœÙK™[˜ÛÙ[™ÈH™\ÜÛœÙK˜\\™[Ù[˜ÛÙ[™ÃBˆÛİ\H™X]]Y[Ûİ\
™\ÜÛœÙK˜ÛÛ[š[œ\œÙ\ˆŠCBˆBˆÈÜXÚYšXÈÛX[š[™È›Üˆ˜]XØ[ˆYÙ\ÃBˆÈXÛÛ\ÜÙH[[Y[È]\™HYš[š][H›İÛÛ[Bˆ›ÜˆYÈ[ˆÛİ\
ÉÜØÜš\	Ë	Üİ[IË	Û˜]‰Ë	ÚXY\‰Ë	Ù›Ûİ\‰Ë	ÚXY	Ë	İ]I×JNƒBˆYË™XÛÛ\ÜÙJ
CBˆBˆÈÛÛ[[Ûˆ˜]XØ[ˆ›Ûİ\ˆ^ÈYÛ›Ü™CBˆ›Ûİ\—ÚÙ^]ÛÜ™ÈHÈÛÜ\šYÚ‹‘XØ\İ\š][H›ÈÛÛ[][šXØ][Û™H‹“Xœ™\šXHY]šXÙH˜]XØ[˜H‹”Ø[HÙYH—CBˆBˆÈÙ]ÛÛ[ÛÛZ[™\ˆH\İX[HHÚ[™ÛHX›HÜˆ]ƒBˆÈ[ÜİÙˆH^\È[œÚYHˆÜˆ\İ\™Xİ^[ˆH›ÙCBˆ^HÛİ\™Ù]İ^
Ù\\˜]ÜH—ˆŠCBˆBˆÈ˜\ÚXÈÛX[\ˆ™[[İ™HH›İÛH\Yˆ]ÛÛZ[œÈH›Ûİ\ˆÙ^]ÛÜ™ÃBˆ›ÜˆÙ^]ÛÜ™[ˆ›Ûİ\—ÚÙ^]ÛÜ™ÎƒBˆYˆÙ^]ÛÜ™[ˆ^ƒBˆ^H^œÜ]
Ù^]ÛÜ™
VÌCBˆBˆ^˜XİYH×CBˆBˆÈ™YÙ^Èš[™Ø[›ÛœÎˆİ\Ú]Ü[Û˜[™]Û[™KÜİ\[ˆØ[‹ˆˆÜˆØ[›Ûˆ‹[ˆ[X™\ƒBˆÈÙH[İÈ›ÜˆÛÛYH˜\šX][Ûˆ[ˆÜXÙ\ÃBˆ]\›ˆH‰ÊÎ—ŸŠWÊŠÎØ[—ŸØ[›ÛŠWÊÊÌKJIÃBˆBˆX]Ú\ÈH\İ
™K™š[™]\Š]\›‹^
JCBˆBˆ›ÜˆH[ˆ˜[™ÙJ[ŠX]Ú\ÊJNƒBˆX]ÚHX]Ú\ÖÚWCBˆØ[›Û—Û[HHX]Ú™Ü›İ\
JCBˆİ\ÜÜÈHX]Ú™[™

CBˆBˆÈ[™ÜÈ\Èİ\Ùˆ™^X]ÚÜˆ[™Ùˆİš[™ÃBˆYˆH
ÈH[ŠX]Ú\ÊNƒBˆ[™ÜÜÈHX]Ú\ÖÚJÌWKœİ\

CBˆ[ÙNƒBˆ[™ÜÜÈH[Š^
CBˆBˆÛÛ[H^Üİ\ÜÜÎ™[™ÜÜ×Kœİš\

CBˆBˆÈÛX[ˆÛÛ[ˆ™[[İ™H][\HÜXÙ\Ë[™H0©ÈÚ\˜Xİ\ƒBˆÛÛ[H™KœİXŠ‰×ŠÉË	×‰ËÛÛ[
HÈÙY\Ú[™ÛH™]Û[™\È›Üˆ\˜YÜ˜\ÃBˆÛÛ[H™KœİXŠ‰ÖÈJÉË	È	ËÛÛ[
CBˆBˆÈš[\ˆYÛ›Ü™HYˆ^\È^™[Y[HÚÜ
ZÙ[HH˜]šYØ][Ûˆœ˜YÛY[
CBˆYˆ[ŠÛÛ[
HˆLƒBˆ^˜XİY˜\[™
È›[HˆØ[›Û—Û[K^ˆÛÛ[JCBˆBˆYˆ›İ^˜XİYƒBˆÈHH˜[˜XÚÈYˆ›ÈØ[‹ˆˆX]Ú\È›İ[™
ÛÛY][Y\ÈYÙ\È\™HİXİ\™YY™™\™[JCBˆÈ]›ÜˆÒPÈÜØ[‹ˆˆ\Èİ[™\™ƒBˆš[
ˆˆ8¦¨;î#È›ÈÙH]Xİ\›Ûˆğè[›Û™\ËˆŠCBˆ[ÙNƒBˆš[
ˆˆ8§!HÛ[Š^˜XİY
_Hğè[›Û™\È^˜pëYÜËˆŠCBˆBˆ™]\›ˆ^˜XİYBˆBˆ^Ù\^Ù\[Ûˆ\ÈNƒBˆš[
ˆ‘\œ›Üˆ›ØÙ\Ø[™Èİ\›NˆÙ_HŠCBˆ™]\›ˆ×CBƒB™YˆXZfj)