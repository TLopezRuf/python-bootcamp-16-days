from bs4 import BeautifulSoup
import requests


RATING_MAP = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5,
}


def obtener_estrellas(libro) -> int:
  rating_tag = libro.select_one("p.star-rating")
  if not rating_tag:
    return 0

  for clase in rating_tag.get("class", []):
    if clase in RATING_MAP:
      return RATING_MAP[clase]
  return 0



def main():
    for pagina in range(1, 51):
        url = f'https://books.toscrape.com/catalogue/page-{pagina}.html'
        respuesta = requests.get(url, timeout=10)

        if respuesta.status_code != 200:
            continue

        sopa = BeautifulSoup(respuesta.text, "html.parser")
        libros = sopa.select("article.product_pod")

        for libro in libros:
            if obtener_estrellas(libro) >= 4:
                enlace = libro.select_one("h3 a")
                if enlace and enlace.has_attr("title"):
                    print(enlace["title"])


if __name__ == "__main__":
  main()