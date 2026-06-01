# DRCS
# Ejercicios en listas
# Importamos líbrerias
import pyfiglet
from colorama import Fore, Style, init
print(pyfiglet.figlet_format('GA1_E1')) # Cremos el título/Encabezado del proyecto
# Le damos color a los numeros
print(Fore.GREEN)
# Creamos 3 listas vacías
lista1 = []
lista2 = []
lista3 = []
for indice in range(1,6):
    lista1.append(int(input("Introduce el elemento %d del vector1:" % indice)))
for indice in range(1,6):
    lista2.append(int(input("Introduce el elemento %d del vector2:" % indice)))

for indice in range(0,5):
    lista3.append(lista1[indice] + lista2[indice])

print("La suma de los vectores es:")
for numero in lista3:
    print(numero," ",end="")