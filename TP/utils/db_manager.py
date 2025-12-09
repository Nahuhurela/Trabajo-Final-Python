import sqlite3
from utils.helpers import imprimir_error
from config import BD_NAME, TABLE_NAME


def conectar_db():
    return sqlite3.connect(BD_NAME) #Acá conectamos con la base de datos y la creamos si no existe
def inicializar_db():
    try:
        with conectar_db() as conn: 
            cursor = conn.cursor()
            sql = f'''CREATE TABLE IF NOT EXISTS {TABLE_NAME} (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                nombre TEXT NOT NULL,
                descripcion TEXT NOT NULL,
                cantidad INTEGER NOT NULL,
                precio REAL NOT NULL,
                categoria TEXT NOT NULL )'''
            cursor.execute(sql)
            conn.commit() #El commit es a la conexión
    
    except sqlite3.Error as e:
        imprimir_error(f"No se pudo inicializar la base de datos: {e}")

def registrar_productos(nombre, descripcion, cantidad, precio, categoria):
    try: 
        with conectar_db() as conn: 
            cursor = conn.cursor() 
            cursor.execute(f"INSERT INTO {TABLE_NAME} (nombre, descripcion, cantidad, precio, categoria) VALUES (?, ?, ?, ?, ?)",(nombre, descripcion, cantidad, precio, categoria)) #insertamos los datos en la tabla y evitamos inyecciones SQL con los signos de pregunta y la tupla y el execute
            conn.commit() 
            return True
    
    except sqlite3.Error as e: #Acá capturamos el error
        imprimir_error(f"No se pudo registrar el producto: {e}") # si hay un error, lo imprimimos
        return False # Si hay un error, devuelve False

def obtener_productos(): # acá obtenemos los productos de la base de datos
    try: 
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"SELECT * FROM {TABLE_NAME}") # 
            productos = cursor.fetchall() #fetchall trae todos los registros y los guarda en una lista en productos
            return productos
    
    except sqlite3.Error as e:
        imprimir_error(f"No se pudo obtener los productos: {e}")
        return None 
    
    def buscar_producto_texto(termino):
        try:
            with conectar_db() as conn:
                cursor = conn.cursor()
                query = f"SELECT * FROM {TABLE_NAME} WHERE nombre LIKE ? OR descripcion LIKE ? OR categoria LIKE ?"
                cursor.execute(query, (f'%{termino}%', f'%{termino}%', f'%{termino}%')) # se usa el operador LIKE para buscar coincidencias parciales
                return cursor.fetchall()
            
        except sqlite3.Error as e:
            imprimir_error(f"No se pudo buscar el producto: {e}")
            return []
    
def actualizar_producto(id_prod, nombre, descripcion, cantidad, precio, categoria):
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            sql = f"UPDATE {TABLE_NAME} SET nombre = ?, descripcion = ?, cantidad = ?, precio = ?, categoria = ? WHERE id = ?"
            cursor.execute(sql, (nombre, descripcion, cantidad, precio, categoria, id_prod))
            if cursor.rowcount > 0:
                conn.commit()
                return True
    
    except sqlite3.Error as e:
        imprimir_error(f"No se pudo actualizar el producto: {e}")
        return False
    
def eliminar_producto(id_prod):
    try:
        with conectar_db() as conn:
            cursor = conn.cursor()
            cursor.execute(f"DELETE FROM {TABLE_NAME} WHERE id = ?", (id_prod,))
            if cursor.rowcount > 0:
                conn.commit()
                return True
            return False     
    except sqlite3.Error as e:
        imprimir_error(f"No se pudo eliminar el producto: {e}")
        return []