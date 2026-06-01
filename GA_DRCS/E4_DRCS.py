# DRCS
# Ejercicios en listas
# Importamos líbrerias
import pyfiglet
from colorama import Fore, Style, init
print(pyfiglet.figlet_format('GA1_E1')) # Cremos el título/Encabezado del proyecto
# Le damos color a los textos
print(Fore.YELLOW)
# Creamos una lista vacía para almacenar los números que introduzca el usuario
lista = []
# Solicitamos el primer número al usuario y lo convertimos a entero (int)
# Esta será la variable que controlará si el bucle comienza o no
numero = int(input("Introduce el numero en la lista: "))
# Iniciamos un bucle que se ejecutará MIENTRAS el número sea positivo o cero (>= 0)
# Si el usuario introduce un número negativo (por ejemplo, -1), el bucle no se ejecuta o se detiene
while numero>= 0:
    # Agregamos el número actual al final de nuestra lista
    lista.append(numero)
    # Solicitamos el siguiente número dentro del bucle para actualizar la variable 'numero'
    # Si este nuevo número es negativo, la condición del 'while' será falsa en la próxima vuelta
    numero = int(input("Introduce el numero en la lista: "))
# Una vez que se sale del bucle (porque se ingresó un número negativo)...
# Usamos un bucle 'for' para recorrer cada elemento que guardamos en la lista
for numero in lista:
    # Imprimimos el número actual seguido de un espacio.
    # El parámetro end=" " evita que cada número se imprima en una línea diferente
    print(numero," ", end= " ")