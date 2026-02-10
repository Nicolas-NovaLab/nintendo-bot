import requests
from bs4 import BeautifulSoup
import json
import time

PRODUTOS = [
    "Nintendo DS",
    "Nintendo DSi",
    "Nintendo 3DS",
    "Nintendo 2DS",
    "New Nintendo 3DS"
]

MAX_PRECO = 1200
RESULTADOS = []

def buscar_mercadolivre(produto):
    url = f"https://lista.mercadolivre.com.br/{produto.replace(' ', '-')}"
    r = requests.get(url, headers={"User-Agent": "Mozilla/5.0"})
    soup = BeautifulSoup(r.text, "html.parser")

    for item in soup.select(".ui-search-result"):
        try:
            titulo = item.select_one("h2").text.strip()
            preco = item.select_one(".price-tag-fraction").text
            preco = int(preco.replace(".", ""))
            link = item.select_one("a")["href"]
            imagem = item.select_one("img")["src"]

            if preco <= MAX_PRECO:
                RESULTADOS.append({
                    "titulo": titulo,
                    "preco": preco,
                    "link": link,
                    "imagem": imagem
                })
        except:
            pass

for p in PRODUTOS:
    buscar_mercadolivre(p)

with open("dados.json", "w", encoding="utf-8") as f:
    json.dump(RESULTADOS, f, ensure_ascii=False, indent=2)

print("Busca finalizada:", len(RESULTADOS), "resultados")
