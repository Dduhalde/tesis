import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

# Conexión a la base de datos
conn = sqlite3.connect('datos_rancagua_2017.db')

# Leer los datos relevantes
query = """
SELECT fecha, hora, agua_1Min
FROM clima
WHERE agua_1Min IS NOT NULL
ORDER BY fecha, hora
"""
df = pd.read_sql_query(query, conn)

# Convertir a datetime
df['datetime'] = pd.to_datetime(df['fecha'] + ' ' + df['hora'], format='%Y-%m-%d %H:%M')

# Convertir temperatura a número
df['agua_1Min'] = pd.to_numeric(df['agua_1Min'], errors='coerce')

# Graficar
plt.figure(figsize=(12, 6))
plt.plot(df['datetime'], df['agua_1Min'], label='Agua 1 Min')

plt.xlabel('Fecha y Hora')
plt.ylabel('Agua 1 Min (mm)')
plt.title('Variación de Agua 1 Min en Junio 2017 (Estación Rancagua)')

# Limitar cantidad de ticks en eje Y
plt.gca().yaxis.set_major_locator(ticker.MaxNLocator(nbins=10))

plt.xticks(rotation=45)
plt.legend()
plt.tight_layout()
plt.savefig('agua_1Min_junio_2017.png', dpi=300)
plt.show()

conn.close()
