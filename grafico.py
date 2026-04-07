import pandas as pd
import matplotlib.pyplot as plt

try:
    # 1. Cargar datos
    df = pd.read_csv('productos.txt')

    # 2. Limpieza y conversión
    # Convertimos a numérico por si acaso quedaron caracteres raros
    df['Precio'] = pd.to_numeric(df['Precio'], errors='coerce')
    df = df.dropna() # Eliminamos filas donde el precio falló

    # 3. Análisis rápido
    print("--- Resumen de Precios ---")
    print(df.describe())
    print(f"\nProducto más caro: {df.loc[df['Precio'].idxmax(), 'Nombre']}")

    # 4. Crear Gráfico
    plt.figure(figsize=(12, 7))
    # Ordenamos por precio para que el gráfico se vea mejor
    df_sorted = df.sort_values('Precio', ascending=False).head(10) # Top 10 más caros
    
    plt.barh(df_sorted['Nombre'], df_sorted['Precio'], color='orange')
    plt.xlabel('Precio (€)')
    plt.title('Top 10 Productos más caros encontrados')
    plt.gca().invert_yaxis() # Para que el más caro salga arriba
    plt.tight_layout()

    plt.show()

except Exception as e:
    print(f"Error al procesar los datos: {e}")