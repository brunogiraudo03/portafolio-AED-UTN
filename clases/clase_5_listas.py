# CLASE 5: Listas (Arreglos/Vectores)
# -----------------------------------
# Variables que pueden guardar MUCHOS datos a la vez.

import random

print("--- Inicio de la Clase 5 ---")

# 1. Creacion y Acceso
# Las posiciones (indices) arrancan en 0.

dias = ["Lunes", "Martes", "Miercoles", "Jueves", "Viernes"]

print("Primer dia:", dias[0])
print("Tercer dia:", dias[2])
print("Ultimo dia:", dias[-1]) # truco python: -1 es el ultimo

# 2. Agregar elementos (append)

numeros = [] # lista vacia
print("Lista vacia:", numeros)

numeros.append(10)
numeros.append(20)
numeros.append(30)
print("Lista con datos:", numeros)

# 3. Recorrer la lista (Iterar)

print("--- Listado de Dias ---")
for d in dias:
    print("- " + d)


# 4. Operaciones comunes
# len() -> longitud
# sum() -> suma total (si son numeros)
# max() -> maximo
# in    -> busqueda rapida

valores = [5, 2, 9, 1, 8]

print("Cantidad de elementos:", len(valores))
print("Suma total:", sum(valores))
print("El maximo es:", max(valores))

if 9 in valores:
    print("El 9 esta en la lista!")


# 5. Carga y Filtrado (Ejemplo tipo parcial)
# Cargar N numeros al azar, y pasar a otra lista solo los mayores a 50.

origen = []
destino = []

cantidad = 10
for i in range(cantidad):
    n = random.randint(0, 100) # num azar entre 0 y 100
    origen.append(n)

# Filtrado
for x in origen:
    if x > 50:
        destino.append(x)

print("\n--- Resultado Filtrado ---")
print("Originales:", origen)
print("Mayores a 50:", destino)
