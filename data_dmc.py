import requests
import json
import os
from dotenv import load_dotenv
import pandas as pd

# Cargar variables de entorno
load_dotenv()

# Obtener credenciales
DMC_API_KEY = os.getenv("DMC_API_KEY")
EMAIL = os.getenv("EMAIL")

station = 330020 # Estacion Quinta Normal, Santiago

def obtener_precipitacion_diaria(station, year, month):
    # Realizar solicitud a la API
    response = json.loads(requests.get("https://climatologia.meteochile.gob.cl/application/serviciosb/getAguaCaidaDiaria/" + str(station) + "?usuario=" + EMAIL + "&token=" + DMC_API_KEY).text)

    # Procesar respuesta
    return response["datosHistoricos"]["diaria"][str(year)][str(month)]

def obtener_datos_15min(station, year, month):
    # Realizar solicitud a la API
    response = json.loads(requests.get("https://climatologia.meteochile.gob.cl/application/servicios/getDatosRecientesEma/" + str(station) + "/" + str(year) + "/" + str(month) + "?usuario=" + EMAIL + "&token=" + DMC_API_KEY).text)

    # Procesar respuesta
    return response["datosEstaciones"]["datos"]

datos_julio_2020 = obtener_datos_15min(station, "2020", "07")

# Convertir la lista de diccionarios en un DataFrame
df = pd.DataFrame(datos_julio_2020)

# Guardar el DataFrame en un archivo Excel
df.to_excel("datos_julio_2020.xlsx", index=False)

# temperatura, punto de rocio, humedad relativa, presion estacion, presion nivel del mar, presion nivel estandar, agua caida 6 horas, agua caida 24 horas, direccion del viento, fuerza del viento
# muestra agua caida al minuto, pero como son datos de 15 minutos, hay muchos vacios y no representa bien.
