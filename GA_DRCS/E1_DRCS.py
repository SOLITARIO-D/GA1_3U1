# DRCS
# Ejercicios en listas
# Importamos líbrerias
import pyfiglet
from colorama import Fore, Style, init
import random # Importamos random: Para usar el generador de números aleatorios integrado de Python
print(pyfiglet.figlet_format('GA1_E1')) # Cremos el título/Encabezado del proyecto
# Le damos color a los numeros
print(Fore.GREEN)
# Creamos una lista vacía
lista_numeros = []
# Primer recorrido para leer lista
for inidice in range(1,11):
    # Agregamos numero aleatorios a la lista vacía
    lista_numeros.append(random.randint(1,10))
# Segundo recorrido para mostrar el resultado
for numero in lista_numeros:
    print(numero , " ", numero ** 2 , " ", numero ** 3)