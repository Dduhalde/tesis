import pandas as pd
import ast
import os
import requests
import zipfile

df = pd.read_csv("estaciones_chile_years.csv")
df_filtered = df[(df['number_of_years'] >= 15) & (df['consecutives'] == True)]
df_sorted = df_filtered.sort_values(by='number_of_years', ascending=False)

for index, row in df_sorted.iterrows():
    station = row['station']
    years = ast.literal_eval(row['years'])
    for year in years:
        folder_name = station
        folder_name = os.path.join("data", station)
        os.makedirs(folder_name, exist_ok=True)
        url = f"https://geodesy.unr.edu/gps_timeseries/IGS20/trop/{station}/{station}.{year}.trop.zip"
        response = requests.get(url)
        if response.status_code == 200:
            file_path = os.path.join(folder_name, f"{station}.{year}.trop.zip")
            with open(file_path, "wb") as f:
                f.write(response.content)
        else:
            print(f"Failed to download {url}")
stations = []
general_list_days_year = []
data_folder = "data"
for station_folder in os.listdir(data_folder):
    station_path = os.path.join(data_folder, station_folder)
    if os.path.isdir(station_path):
        list_days_year = []
        for zip_file in os.listdir(station_path):
            if zip_file.endswith(".zip"):
                zip_path = os.path.join(station_path, zip_file)
                with zipfile.ZipFile(zip_path, 'r') as zf:
                    num_files = len(zf.namelist())
                    list_days_year.append(num_files)
        stations.append(station_folder)
        general_list_days_year.append(list_days_year)

df = pd.DataFrame(stations, columns=['station'])
df['days_per_year'] = general_list_days_year
df.to_csv("rank_stations.csv", index=False)

df1 = pd.read_csv("estaciones_chile_years.csv")
df2 = pd.read_csv("rank_stations.csv")

df_merged = pd.merge(df1, df2, on='station', how='inner')
df_merged.to_csv("final_stations.csv", index=False)