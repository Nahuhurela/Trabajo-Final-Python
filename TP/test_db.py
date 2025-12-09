import sqlite3
import os

print("Carpeta donde se está ejecutando el script:")
print(os.getcwd())

print("Ruta absoluta de inventario.db:")
print(os.path.abspath("inventario.db"))

conn = sqlite3.connect("inventario.db")
cur = conn.cursor()

try:
    cur.execute("PRAGMA table_info(productos)")
    columnas = cur.fetchall()
    print("Columnas de la tabla 'productos':")
    print(columnas)
except Exception as e:
    print("Error al leer columnas:", e)

conn.close()
