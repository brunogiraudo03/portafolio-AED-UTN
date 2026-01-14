# CLASE 3: Ciclos de Repeticion (Bucles)
# -------------------------------------
# Permiten repetir codigo muchas veces sin escribirlo de nuevo.

import random # Libreria para numeros aleatorios (usada mas adelante)

print("--- Inicio de la Clase 3 ---")

# 1. Ciclo While (Mientras)
# Repite MIENTRAS la condicion sea verdadera.
# Ojo: Si no cambiamos la condicion adentro, se hace infinito.

print("Conteo regresivo:")
contador = 5

while contador > 0:
    print(contador)
    contador = contador - 1 # IMPORTANTE: achicar el contador

print("Despegue!")

# Uso comun: Validar datos
# Pedi un numero hasta que me den uno positivo

numero = -1
while numero < 0:
    numero = int(input("Ingrese un numero positivo para seguir: "))
    if numero < 0:
        print("Error, debe ser positivo.")

print("Gracias, ingresaste:", numero)


# 2. Ciclo For (Para)
# Se usa cuando sabemos cuantas veces queremos repetir algo (Recorridos).
# range(inicio, fin, paso)

print("Tabla del 5:")
for i in range(1, 11): # va del 1 al 10 (el 11 no entra)
    res = 5 * i
    print("5 x", i, "=", res)


# 3. Acumuladores y Contadores en ciclos
# Ejercicio: Ingresar 5 numeros y calcular promedio y contar pares.

suma_total = 0
cant_pares = 0
vueltas = 5

print("--- Procesando", vueltas, "numeros ---")

for x in range(vueltas):
    val = int(input("Ingrese valor: "))
    
    # Acumulador: suma valores variables
    suma_total += val  # es igual a: suma_total = suma_total + val
    
    # Contador: cuenta de a 1 (generalmente) bajo condicion
    if val % 2 == 0:
        cant_pares += 1

promedio = suma_total / vueltas

print("Resultados:")
print("Suma total:", suma_total)
print("Promedio:", promedio)
print("Cantidad de Pares:", cant_pares)
