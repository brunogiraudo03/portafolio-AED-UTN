# CLASE 9: Manejo de Archivos
# -----------------------------
# Hasta ahora, si cerramos el programa, los datos se pierden.
# Los archivos permiten guardar informacion para siempre (Persistencia).

print("--- Inicio de la Clase 9 ---")

# 1. Escritura de Archivos (Modo 'w')
# 'w' = Write (Escribir). Si el archivo no existe, lo crea.
# OJO: Si existe, LO BORRA y escribe encima.

print("Guardando informacion...")
nombres = ["Ana", "Ezequiel", "Maria", "Juan"]

# 'with open' es la forma segura. Abre y cierra el archivo solo.
with open("lista_nombres.txt", "w") as archivo:
    archivo.write("--- Lista de Invitados ---\n") # \n es un salto de linea (enter)
    
    for n in nombres:
        linea = "Invitado: " + n + "\n"
        archivo.write(linea)

print("Archivo 'lista_nombres.txt' creado con exito!")


# 2. Lectura de Archivos (Modo 'r')
# 'r' = Read (Leer). Es el default.

print("\n--- Leyendo el archivo ---")

try:
    with open("lista_nombres.txt", "r") as archivo:
        contenido = archivo.read() # Lee TODO junto
        print(contenido)
        
except FileNotFoundError:
    print("Error: El archivo no existe.")


# 3. Agregando informacion (Modo 'a')
# 'a' = Append (Agregar al final). NO borra lo anterior.

nuevo_invitado = input("Ingrese un nuevo invitado para agregar: ")

with open("lista_nombres.txt", "a") as archivo:
    archivo.write("Invitado: " + nuevo_invitado + "\n")

print("Se agrego correctamente.")


# 4. Lectura Linea por Linea
# Ideal cuando el archivo es gigante y no queremos cargar todo en memoria.

print("\n--- Procesando linea por linea ---")
with open("lista_nombres.txt", "r") as archivo:
    for linea in archivo:
        # linea.strip() saca el \n que sobra
        print("Leyendo renglon ->", linea.strip())

