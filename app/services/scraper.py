import requests
from bs4 import BeautifulSoup
from app.config import settings


async def scrape_passport_ids() -> list[str]:
    """
    Realiza scraping para obtener IDs de pasaportes de la página de becarios.
    Returns lista de passport_ids encontrados.
    """
    try:
        # 1. Realizar la petición a la web
        response = requests.get(settings.SCRAPING_URL, timeout=10)
        response.raise_for_status() # Lanza error si la página no carga
        
        # 2. Parsear el HTML
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # 3. Buscar el contenedor principal del artículo
        # En Joomla (que es lo que usa el SRE), el contenido suele estar en item-page o article
        content = soup.find('div', {'itemprop': 'articleBody'}) or soup.find('div', {'class': 'item-page'})
        
        if not content:
            print("No se encontró el contenedor principal de datos.")
            return
        tablas = soup.find_all('table')
        
        if not tablas:
            print("No se encontró ninguna tabla en la página.")
            return

        resultados = []
        for tabla in tablas:
            # 2. Iterar por cada fila (tr)
            filas = tabla.find_all('tr')
            
            for i, fila in enumerate(filas):
                columnas = fila.find_all('td')
                
                # 3. Verificar que la fila tenga al menos 3 columnas
                if len(columnas) >= 3:
                    # Obtenemos el texto del tercer td (índice 2)
                    # .get_text(strip=True) limpia espacios en blanco y saltos de línea
                    dato_tercer_td = columnas[2].get_text(strip=True)
                    
                    # Opcional: Evitar encabezados de tabla (si el texto es "Pasaporte", por ejemplo)
                    if dato_tercer_td:
                        resultados.append(dato_tercer_td)
        
        return list(set(resultados))

    except requests.exceptions.RequestException as e:
        print(f"Error de red: {e}")
    #     async with httpx.AsyncClient(timeout=30.0) as client:
    #         response = await client.get(settings.SCRAPING_URL)
    #         response.raise_for_status()

    #         soup = BeautifulSoup(response.text, "html.parser")

    #         passport_ids = []
    #         for element in soup.find_all('td'):
    #             text = element.strip()
    #             if text and len(text) >= 6:
    #                 passport_ids.append(text)

    #         return list(set(passport_ids))
    # except Exception as e:
    #     print(f"Error en scraping: {e}")
    #     return []


def find_matches(scraped_passports: list[str], stored_passports: list[str]) -> set[str]:
    """Encuentra coincidencias entre passport_ids del scraping y los almacenados."""
    scraped_set = set(scraped_passports)
    return scraped_set.intersection(set(stored_passports))