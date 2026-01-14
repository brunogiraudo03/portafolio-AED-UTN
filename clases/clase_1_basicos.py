# CLASE 1: Introduccion a Python y Variables
# -----------------------------------------
# En esta clase repazamos los conceptos basicos de entrada, proceso y salida.

print("--- Inicio de la Clase 1 ---")

# 1. Variables y Tipos de Datos
# Python detecta el tipo de dato automaticamente.

numero_entero = 10         # int
numero_decimal = 5.5       # float
texto = "Hola Mundo"       # str
bandera = True             # bool

# print sirve para mostrar informacion en pantalla
print("Ejemplo de variables:")
print(numero_entero)
print(texto)

# 2. Operaciones Aritmeticas Basicas
# Suma (+), Resta (-), Multiplicacion (*), Division (/)

a = 20
b = 3

suma = a + b
resta = a - b
producto = a * b
division = a / b          # da con decimales
division_entera = a // b  # corta los decimales
resto = a % b             # lo que sobra de la division (muy util)

print("Resultados matematicos:")
print("Suma:", suma)
print("Division Entera:", division_entera)
print("Resto de 20 dividido 3:", resto)

# 3. Entrada de Datos (Input)
# Todo lo que entra por input es TEXTO (str), hay que convertirlo (castear)
# si queremos usarlo para matematicas.

print("--- Ejercicio Rapido ---")
nombre_usuario = input("Ingrese su nombre: ")
edad_usuario = int(input("Ingrese su edad: ")) # convertimos a entero

# Calculo simple
edad_futura = edad_usuario + 10

print("Hola", nombre_usuario, "en 10 años tendras:", edad_futura)

# Nota: Recuerda siempre convertir los inputs si vas a sumar o restar!
