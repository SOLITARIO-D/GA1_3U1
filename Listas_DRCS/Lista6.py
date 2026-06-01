# DRCS
# Listas en Python

# Lista de dispositivos
dispositivos = ["Laptop", "Tablet", "Celular", "SmartWatch"]

# Eliminamos un elemento
dispositivos.remove("Tablet") # Elimina 'Tablet'

# Recorremos la lista para mostrar los dispositivos restantes
print("Inventario actual de dispositivos: ")
for item in dispositivos:
    print("✅", item)