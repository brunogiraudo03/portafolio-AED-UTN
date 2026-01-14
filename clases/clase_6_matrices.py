# CLASE 6: Matrices (Listas de Listas)
# ------------------------------------
# Una matriz es una tabla con filas y columnas.
# En Python, es una lista donde cada elemento es otra lista.

print("--- Inicio de la Clase 6 ---")

# 1. Concepto Basico
# Matriz de 3 filas x 3 columnas

tablero = [
    [1, 2, 3],  # Fila 0
    [4, 5, 6],  # Fila 1
    [7, 8, 9]   # Fila 2
]

# Acceso: matriz[fila][columna]
print("Elemento central (1,1):", tablero[1][1])
print("Esquina inferior derecha (2,2):", tablero[2][2])


# 2. Recorrido de Matriz (Doble For)
# Necesitamos dos ciclos: uno para filas, otro para columnas.

print("\n--- Imprimiendo Tablero ---")
for f in range(3): # range de filas
    for c in range(3): # range de columnas
        print(tablero[f][c], end=" ") # end=" " evita el enter
    print() # enter al terminar la fila


# 3. Cargar Matriz Dinamicamente
# Creamos una matriz de 3x3 llena de ceros.

filas = 3
cols = 3
matriz_ceros = []

for f in range(filas):
    fila_aux = [0] * cols # crea [0, 0, 0]
    matriz_ceros.append(fila_aux)

# Modificamos algunos valores
matriz_ceros[0][0] = 9
matriz_ceros[1][1] = 5
matriz_ceros[2][2] = 1

print("\n--- Matriz Modificada ---")
for filas in matriz_ceros:
    print(filas) # Python imprime la lista entera, se feo pero sirve


# 4. Sumar todos los elementos

acumulador = 0
for f in range(3):
    for c in range(3):
        valor = tablero[f][c]
        acumulador += valor

print("\nLa suma de todo el tablero es:", acumulador)


# DESAFIO FINAL:
# Intentar hacer un "Buscaminas" simple o un "Batalla Naval"
# usando matrices para el mapa.
