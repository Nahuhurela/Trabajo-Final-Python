import os
from colorama import init, Fore, Style

#Inicio colorama
init(autoreset=True)

#Creo la función para limpiar la pantalla
def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

#Creación de funciones para modularizar esta wea uvu

def imprimir_titulo(texto): #Porque el autocompletar me toma lo mismo que el proyecto? zozpechozo
    print(f"\n{Fore.CYAN}{Style.BRIGHT} === {texto.upper()} === {Style.RESET_ALL}\n")

def imprimir_error(texto):
    print(f"{Fore.RED} Error: {texto}{Style.RESET_ALL}")
# Tremendo como....me da miedo el autocompletar

def imprimir_exito(texto):
    print(f"{Fore.GREEN} Éxito: {texto}{Style.RESET_ALL}")

def validar_input_string(prompt): #Toma la data que el usuario ingresa y lo pega como mensaje o algo así
    while True:
        dato = input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL}") # ingresa el nombre del producto
        if dato:
            return dato
        imprimir_error(" El campo no puede estar vacio, date cuenta amix") or ("Dale flaco, está vacio")

def validar_input_float(prompt):
    while True:
        try:
            dato = float(input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL}")) 
            if dato >= 0:
                return dato
            imprimir_error("Valor positivo o nada papu")
        except ValueError:
            imprimir_error("Dame un número valido, pedazo de logi")

def validar_input_int(prompt):
    while True:
        try:
            dato = int(input(f"{Fore.YELLOW}{prompt}{Style.RESET_ALL}")) 
            if dato >= 0:
                return dato
            imprimir_error("Valor positivo o nada papu")
        except ValueError:
            imprimir_error("Dame un número valido, pedazo de logi")