import pandas as pd
import requests
import re

url = "https://geodesy.unr.edu/gps_timeseries/IGS20/trop/"

df = pd.read_csv("estaciones_chile.csv")

list_of_years = []
list_of_number_of_years = []
list_of_consecutives = []

for index, row in df.iterrows():
    station = row['station']
    print(f"Processing station: {station}")

    temp_url = url + station
    print(f"Fetching data from: {temp_url}")

    try:
        r = requests.get(temp_url)
        years = re.findall(rf'{station}\.(\d{{4}})\.trop\.zip', r.text)
        years_list = sorted(set(int(y) for y in years))
        number_of_years = len(years_list)
        consecutives = all(b - a == 1 for a, b in zip(years_list, years_list[1:]))
    except Exception as e:
        years_list = []
        number_of_years = 0
        consecutives = False

    list_of_years.append(years_list)
    list_of_number_of_years.append(number_of_years)
    list_of_consecutives.append(consecutives)

df['years'] = list_of_years
df['number_of_years'] = list_of_number_of_years
df['consecutives'] = list_of_consecutives

df.to_csv("estaciones_chile_years.csv", index=False)