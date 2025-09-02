import sqlite3

# Ruta al archivo de la base de datos
db_path = 'datos_rancagua.db'

# Conexión a la base de datos
conn = sqlite3.connect(db_path)
cursor = conn.cursor()


cursor.execute(f"SELECT fecha, COUNT(*) FROM clima GROUP BY fecha")
rows = cursor.fetchall()
for row in rows:
    print(row)

# Cerrar la conexión
conn.close()