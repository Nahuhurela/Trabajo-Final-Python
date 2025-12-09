from utils.helpers import *
from utils import db_manager
import sys


def mostrar_tabla(productos):
    """Muestra los productos en formato de tabla"""
    if not productos:
        print("No hay productos para mostrar.")
        return

    # Encabezados de la tabla
    print(f"{'ID':<5} {'Nombre':<20} {'Descripción':<25} {'Cantidad':<10} {'Precio':<12} {'Categoría':<15}")
    print("-" * 92)
    
    # Filas de productos
    for prod in productos:
        id_, nombre, descripcion, cantidad, precio, categoria = prod
        # Truncar textos largos
        nombre_corto = nombre[:18] if len(nombre) > 18 else nombre
        desc_corta = descripcion[:23] if len(descripcion) > 23 else descripcion
        categ_corta = categoria[:13] if len(categoria) > 13 else categoria
        
        print(f"{id_:<5} {nombre_corto:<20} {desc_corta:<25} {cantidad:<10} ${precio:<11.2f} {categ_corta:<15}")
    
    print("-" * 92)


def menu_registrar():
    """Menú para registrar un nuevo producto"""
    imprimir_titulo("Registrar Nuevo Producto")
    
    nombre = validar_input_string("Ingrese el nombre del producto: ")
    desc = input("Ingrese la descripción del producto: ").strip()
    if not desc:
        imprimir_error("La descripción no puede estar vacía")
        return
    
    categ = validar_input_string("Ingrese la categoría del producto: ")
    cantidad = validar_input_int("Ingrese la cantidad inicial del producto: ")
    precio = validar_input_float("Ingrese el precio del producto: ")

    if db_manager.registrar_productos(nombre, desc, cantidad, precio, categ):
        imprimir_exito("Producto registrado exitosamente.")


def menu_mostrar():
    """Menú para mostrar todos los productos"""
    imprimir_titulo("Lista de Productos")
    productos = db_manager.obtener_productos()
    mostrar_tabla(productos)


def menu_actualizar():
    """Menú para actualizar un producto existente"""
    imprimir_titulo("Actualizar Producto")
    menu_mostrar()
    
    id_prod = validar_input_int("Ingrese el ID del producto a actualizar: ")

    producto_actual = db_manager.buscar_producto_id(id_prod)
    if not producto_actual:
        imprimir_error("Producto no encontrado.")
        return

    print(f"\nProducto actual: {producto_actual[1]}")
    print("Deje en blanco para mantener el valor actual.\n")

    # Solicitar nuevos valores o mantener los actuales
    nuevo_nombre = input(f"Nombre [{producto_actual[1]}]: ").strip() or producto_actual[1]
    nuevo_desc = input(f"Descripción [{producto_actual[2]}]: ").strip() or producto_actual[2]
    
    nueva_cant_str = input(f"Cantidad [{producto_actual[3]}]: ").strip()
    nueva_cant = int(nueva_cant_str) if nueva_cant_str.isdigit() else producto_actual[3]
    
    precio_str = input(f"Precio [{producto_actual[4]}]: ").strip()
    try:
        nuevo_precio = float(precio_str) if precio_str else producto_actual[4]
    except ValueError:
        nuevo_precio = producto_actual[4]
    
    nuevo_categ = input(f"Categoría [{producto_actual[5]}]: ").strip() or producto_actual[5]

    if db_manager.actualizar_producto(id_prod, nuevo_nombre, nuevo_desc, nueva_cant, nuevo_precio, nuevo_categ):
        imprimir_exito("Producto actualizado exitosamente.")
    else:
        imprimir_error("No se pudo actualizar el producto.")


def menu_eliminar():
    """Menú para eliminar un producto"""
    imprimir_titulo("Eliminar Producto")
    menu_mostrar()
    
    id_prod = validar_input_int("ID del producto a eliminar: ")
    
    # Verificar que el producto existe
    producto = db_manager.buscar_producto_id(id_prod)
    if not producto:
        imprimir_error("No se encontró el producto con ese ID.")
        return
    
    # Confirmar eliminación
    print(f"\nProducto a eliminar: {producto[1]}")
    confirm = input("¿Está seguro que desea eliminar este producto? (s/n): ").lower()
    
    if confirm == 's':
        if db_manager.eliminar_producto(id_prod):
            imprimir_exito("Producto eliminado exitosamente.")
        else:
            imprimir_error("No se pudo eliminar el producto.")
    else:
        print("Operación cancelada.")


def menu_buscar():
    """Menú para buscar productos"""
    imprimir_titulo("Búsqueda de productos")
    print("1. Buscar por ID")
    print("2. Buscar por nombre, descripción o categoría")
    opcion = input("Opción: ").strip()

    if opcion == "1":
        id_prod = validar_input_int("ID: ")
        res = db_manager.buscar_producto_id(id_prod)
        if res:
            mostrar_tabla([res])
        else:
            imprimir_error("No se encontró ningún producto con ese ID.")

    elif opcion == "2":
        termino = validar_input_string("Término de búsqueda: ")
        res = db_manager.buscar_producto_texto(termino)
        if res:
            mostrar_tabla(res)
        else:
            print("No se encontraron productos que coincidan con la búsqueda.")
    else:
        imprimir_error("Opción inválida")


def main():
    """Función principal del programa"""
    db_manager.inicializar_db()

    while True:
        print("\n" + "="*40)
        print("   GESTIÓN DE INVENTARIO")
        print("="*40)
        print("1. Registrar producto")
        print("2. Mostrar todos los productos")
        print("3. Actualizar producto")
        print("4. Eliminar producto")
        print("5. Buscar producto")
        print("6. Salir")
        print("="*40)

        opcion = input("\nSeleccione una opción: ").strip()
        
        if opcion == '1':
            menu_registrar()
        elif opcion == '2':
            menu_mostrar()
        elif opcion == '3':
            menu_actualizar()
        elif opcion == '4':
            menu_eliminar()
        elif opcion == '5':
            menu_buscar()
        elif opcion == '6':
            print("\n👋 Saliendo del sistema...")
            sys.exit()
        else:
            imprimir_error("Opción no válida, intenta de nuevo")


if __name__ == "__main__":
    main()
