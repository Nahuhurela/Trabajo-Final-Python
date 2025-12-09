import os
import sqlite3

print("Archivo donde se está ejecutando el script:")
print(os.path.abspath(__file__))

print("Carpeta de trabajo actual:")
print(os.getcwd())

print("Ruta real de productos.db que se está abriendo:")
print(os.path.abspath("productos.db"))

conn = sqlite3.connect("productos.db")
cursor = conn.cursor()

try:
    cursor.execute("PRAGMA table_info(productos)")
    cols = cursor.fetchall()
    print("Columnas reales de la tabla productos:")
    print(cols)
except Exception as e:
    print("Error al leer la tabla:", e)

conn.close()
