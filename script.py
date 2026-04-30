import requests
from bs4 import BeautifulSoup
import pandas as pd

def capturar_datos(url):
    # 1. Realizar la petición a la web
    headers = {'User-Agent': 'Mozilla/5.0'} # Simula un navegador real
    respuesta = requests.get(url, headers=headers)
    
    if respuesta.status_code == 200:
        # 2. Parsear el contenido HTML
        soup = BeautifulSoup(respuesta.text, 'html.parser')
        
        # 3. Buscar elementos (ejemplo: todos los títulos h3 de libros)
        items = soup.find_all('h3')
        
        lista_nombres = []
        for item in items:
            nombre = item.get_text(strip=True)
            lista_nombres.append(nombre)
            
        return lista_nombres
    else:
        print(f"Error al acceder: {respuesta.status_code}")
        return []

# --- Ejecución Principal ---
url_objetivo = "http://books.toscrape.com/"
datos = capturar_datos(url_objetivo)

# 4. Crear un DataFrame y exportar
if datos:
    df = pd.DataFrame(datos, columns=['Titulo del Producto'])
    df.to_csv('reporte_productos.csv', index=False)
    print("¡Reporte generado con éxito!")
    
print(df.head())  # Esto muestra las primeras 5 filas en la terminal
print(f"Total de registros encontrados: {len(df)}")    