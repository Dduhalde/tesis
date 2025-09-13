import pandas as pd
import geopandas as gpd
from shapely.geometry import Point

# Leer tu txt
df = pd.read_csv("stalatlon.csv")

# Cargar mapa mundial
world = gpd.read_file("https://raw.githubusercontent.com/datasets/geo-countries/master/data/countries.geojson")

# Filtrar Chile
chile = world[world['name'] == "Chile"]

# Crear GeoDataFrame con tus puntos
gdf = gpd.GeoDataFrame(
    df,
    geometry=[Point(lon, lat) for lon, lat in zip(df["Longitude"], df["Latitude"])],
    crs="EPSG:4326"
)

# Filtrar solo estaciones dentro de Chile
gdf_chile = gdf[gdf.within(chile.geometry.iloc[0])]

gdf_chile.drop(columns=["geometry", " IGS", " DOMES"]).to_csv("estaciones_chile.csv", index=False)

print(gdf_chile)
