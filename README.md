Este repositorio contiene dos herramientas desarrolladas en Python para realizar web scraping en Amazon, diseñadas con diferentes niveles de complejidad según el objetivo del usuario.

Contenido del Repositorio
Scraper Educativo (Básico): Un script sencillo, ideal para quienes están comenzando. Está estructurado de forma clara para que sea fácil de entender, comentar y modificar a tu gusto.

Scraper de Análisis (Estudio de Mercado): Este es el script principal que utilicé para realizar un estudio real sobre el precio de las memorias RAM. Incluye la exportación de datos a .txt y un análisis posterior con Pandas y Matplotlib.

IMPORTANTE
Este script está diseñado exclusivamente para funcionar en Amazon. Debido a que el scraping depende de la estructura del sitio, no funcionará en otras plataformas a menos que compartan exactamente la misma jerarquía de etiquetas HTML.

Requisitos
Para ejecutar el estudio de precios, asegúrate de tener instaladas las siguientes librerías:

Bash
pip install requests beautifulsoup4 pandas matplotlib
