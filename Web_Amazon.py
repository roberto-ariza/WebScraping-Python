import requests
from bs4 import BeautifulSoup
import os
url=input('Introduce la url de Amazon')

headers = {
    'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36',
    'Accept-Language': 'es-ES,es;q=0.9',
}

respuesta = requests.get(url, headers=headers, timeout=10)
soup = BeautifulSoup(respuesta.text, 'html.parser')

productos = soup.find_all('div', {'data-component-type': 's-search-result'})

print(f'Total de productos encontrados: {len(productos)}')


for producto in productos:
    # Nombre
    nombre = producto.find('h2')
    # Precio
    precio = producto.find('span', class_='a-price-whole')
    
    if nombre and precio:
        print(f"{nombre.text.strip()[:50]} → {precio.text}€")

