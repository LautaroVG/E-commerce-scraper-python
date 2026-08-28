import requests
from bs4 import BeautifulSoup
import pandas as pd

def capturar_datos(url):
    
    headers = {'User-Agent': 'Mozilla/5.0'} 
    respuesta = requests.get(url, headers=headers)
    
    if respuesta.status_code == 200:
        
        soup = BeautifulSoup(respuesta.text, 'html.parser')
        
       
        items = soup.find_all('h3')
        
        lista_nombres = []
        for item in items:
            nombre = item.get_text(strip=True)
            lista_nombres.append(nombre)
            
        return lista_nombres
    else:
        print(f"Error al acceder: {respuesta.status_code}")
        return []


url_objetivo = "http://books.toscrape.com/"
datos = capturar_datos(url_objetivo)


if datos:
    df = pd.DataFrame(datos, columns=['Titulo del Producto'])
    df.to_csv('reporte_productos.csv', index=False)
    print("¡Reporte generado con éxito!")
    
print(df.head())
print(f"Total de registros encontrados: {len(df)}")    
