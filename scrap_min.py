import requests
from bs4 import BeautifulSoup
import sqlite3
# Crear conexión y cursor a la base de datos SQLite
conn = sqlite3.connect('datos_rancagua.db')
cursor = conn.cursor()

# Crear tabla si no existe
cursor.execute('''
CREATE TABLE IF NOT EXISTS clima (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    fecha TEXT,
    hora TEXT,
    temperatura_Seco TEXT,
    temperatura_Rocio TEXT,
    temperatura_Ts10 TEXT,
    temperatura_Ts30 TEXT,
    viento_DDInst TEXT,
    viento_FFInst TEXT,
    viento_DD10Min TEXT,
    viento_FF10Min TEXT,
    viento_FFMaximo TEXT,
    humedad TEXT,
    presion_QFE TEXT,
    presion_QFF TEXT,
    presion_QNH TEXT,
    agua_1Min TEXT,
    agua_3Min TEXT
)
''')
conn.commit()

meses_2024 = {
    "01": 31,
    "02": 29,
    "03": 31,
    "04": 30,
    "05": 31,
    "06": 30,
    "07": 31,
    "08": 31,
    "09": 30,
    "10": 31,
    "11": 30,
    "12": 31
}

año = "2024"
estacion = "340045"

cookies = {'PHPSESSID': 'tl85sk8njoceqe2l4ekrgcj3ui'}

for mes, dias in meses_2024.items():
    for dia in range(1, dias + 1):
        fecha = f"{año}-{mes}-{dia:02d}"
        print(fecha)
        url = f"https://climatologia.meteochile.gob.cl/application/diario/datosDiariosEstacionAutomatica/{estacion}/{año}/{mes}/{dia}"

        response = requests.get(url, cookies=cookies)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, 'html.parser')

        tablas = soup.find_all('table')
        if tablas:
            tabla = tablas[-1]
            filas = tabla.find_all('tr')
            for fila in filas:
                columnas = fila.find_all(['td', 'th'])
                datos = [col.text.strip() for col in columnas]
                if len(datos) == 16:
                    cursor.execute('''
                        INSERT INTO clima (
                            fecha, hora, temperatura_Seco, temperatura_Rocio, temperatura_Ts10,
                            temperatura_Ts30, viento_DDInst, viento_FFInst, viento_DD10Min,
                            viento_FF10Min, viento_FFMaximo, humedad, presion_QFE, presion_QFF,
                            presion_QNH, agua_1Min, agua_3Min
                        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                    ''', [fecha] + datos)
                    conn.commit()
                
        else:
            print("No se encontró ninguna tabla en la página.")
    break

# Se pierden 16 datos en un mes, menos de 0,03% (Tendría que ver si es un error al cargar en la base de datos o que)

# Estandarizar formato al de .zip https://climatologia.meteochile.gob.cl/application/historico/datosHistoricosEma/340045
# 340045_202401_AguaCaida