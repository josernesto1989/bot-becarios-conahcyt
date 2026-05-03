import requests
from bs4 import BeautifulSoup
import re

def scrape_pasaportes():
    url = "https://consulmex.sre.gob.mx/la-habana/index.php/avisos/78-becarios-conacyt"
    
    try:
        # 1. Realizar la petición a la web
        response = requests.get(url, timeout=10)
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
        
        # 4. Mostrar resultados
        print(f"Datos extraídos de la tercera columna ({len(resultados)} filas):")
        for r in resultados:
            print(f"-> {r}")

    except requests.exceptions.RequestException as e:
        print(f"Error de red: {e}")

if __name__ == "__main__":
    scrape_pasaportes()