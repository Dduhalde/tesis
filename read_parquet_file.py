import pandas as pd

# Ruta al archivo parquet
file_path = 'BAVE.parquet'

# Leer el archivo parquet
df = pd.read_parquet(file_path)

# Mostrar las primeras filas
df_jun2017 = df.loc['2017-06-01':'2017-06-30']
print(df_jun2017)

import matplotlib.pyplot as plt

plt.figure(figsize=(12, 6))
plt.plot(df_jun2017.index, df_jun2017['wv'], marker='o', markersize=0.1)
plt.xlabel('Fecha')
plt.ylabel('PWV (mm)')
plt.title('Variación de PWV en Junio 2017 (Estación BAVE)')
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('pwv_junio_2017.png', dpi=300)
plt.show()