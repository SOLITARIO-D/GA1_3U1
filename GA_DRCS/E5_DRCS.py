# DRCS
# Ejercicios en listas
# Importamos líbrerias
import pyfiglet
from colorama import Fore, Style, init
import random # Importamos random: Para usar el generador de números aleatorios integrado de Python
print(pyfiglet.figlet_format('GA1_E1')) # Cremos el título/Encabezado del proyecto
# Le damos color a los numeros
print(Fore.MAGENTA)
# Creamos una lista vacía
lista = []
for indice in range (1,11):
    lista.append(random.randint(1,10))
# Ordeno la lista
lista.sort()

# Recorro el vector ordenado
for numero in lista:
    print(numero, " " , end="")