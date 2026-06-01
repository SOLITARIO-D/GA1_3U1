# DRCS
# Ejercicios en listas
# Importamos líbrerias
import pyfiglet
from colorama import Fore, Style, init
print(pyfiglet.figlet_format('GA1_E1')) # Cremos el título/Encabezado del proyecto
# Le damos color a los textos
print(Fore.CYAN)
# Creamos una lista vacía
notas = []
# Iteramos 5 veces (del 1 al 5) usando la variable 'indice' para llevar la cuenta
for indice in range(1,6):
    # Creamos un bucle infinito que no parará hasta que el usuario introduzca una nota válida
    while True:
        # Solicitamos la nota al usuario, la convertimos a entero (int)
        # y usamos '%d' para mostrar dinámicamente el número de nota actual
        nota = int(input("Introduce la nota %d:" % indice))
        # Validamos que la nota esté en el rango correcto (entre 0 y 100)
        if nota >= 0 and nota <= 100 :
            # Si es válida, rompemos (break) el bucle 'while' para pasar a la siguiente nota
            break
    # Agregamos la nota validada a nuestra lista 'notas'
    notas.append(nota)

# Muestro los resultados
# Imprimimos el encabezado. El parámetro end="" evita que salte de línea automáticamente
print("Notas: ",end="")
# Recorremos la lista 'notas' para imprimir cada una separada por un espacio
for nota in notas:
    print(nota," ",end="")
print()
# Calculamos y mostramos las estadísticas utilizando funciones nativas de Python:

print("Nota media: ",sum(notas)/len(notas)) # - sum(notas) / len(notas) calcula la media (suma total dividida entre el número de elementos)
print("Nota max: ",max(notas)) # - max(notas) devuelve el valor más alto de la lista
print("Nota min: ", min(notas)) # - min(notas) devuelve el valor más bajo de la lista