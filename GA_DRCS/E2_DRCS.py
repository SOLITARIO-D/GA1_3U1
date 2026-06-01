# DRCS
# Ejercicios en listas
# Importamos líbrerias
import pyfiglet
from colorama import Fore, Style, init
print(pyfiglet.figlet_format('GA2_E1')) # Cremos el título/Encabezado del proyecto
# Le damos color a los textos
print(Fore.RED)
# Creamos dos listas vacías
lista1 = []
lista2 = []
# Recorremos la lista 1 y lee cada uno de los elementos por teclado
for indice in range(1,6):
    # Pedimos un valor y lo agregamos a la primera lista vacía
    lista1.append(input("😇 Dame la cadena %d: " % indice))
# Copio la lista1 en la lista2 en orden inverso
lista2 = lista1[::-1]

# Recorro el vector 2 para mostrarlo
for cadena in lista2:
    print(cadena)