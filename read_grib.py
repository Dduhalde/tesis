import polars as pl
import xarray as xr

# Leer archivo GRIB con xarray y cfgrib
ds = xr.open_dataset("download.grib", engine="cfgrib")

# Pasar a pandas
df_pandas = ds.to_dataframe().reset_index()

# Convertir a polars
df_polars = pl.from_pandas(df_pandas)

print(df_polars.head())
