# CLASE 4: Funciones y Modularizacion
# -----------------------------------
# Las funciones nos permiten dividir el problema en partes mas chicas.
# "Divide y venceras".

print("--- Inicio de la Clase 4 ---")

# 1. Definicion simple
# def nombre_funcion():

def saludar():
    print("Hola! Bienvenido al sistema.")
    print("Espero que tengas un buen dia.")

# Llamada a la funcion
saludar()


# 2. Funciones con Parametros
# Le pasamos datos para que trabaje.

def verificar_paridad(numero):
    if numero % 2 == 0:
        print("El numero", numero, "es PAR")
    else:
        print("El numero", numero, "es IMPAR")

n = int(input("Ingrese nro para analizar paridad: "))
verificar_paridad(n)


# 3. Funciones con Retorno (return)
# Hacen un calculo y DEVUELVEN el resultado. No imprimen.
# Son las mas utiles porque el resultado lo puedo usar para otra cosa.

def calcular_mayor(a, b):
    if a > b:
        return a
    else:
        return b

val1 = 100
val2 = 500
mayor = calcular_mayor(val1, val2)

print("El mayor entre", val1, "y", val2, "es:", mayor)


# 4. Ejemplo Integrador
# Funcion para calcular superficie de un circulo
# Sup = pi * radio^2

def superficie_circulo(radio):
    pi = 3.14159
    sup = pi * (radio ** 2)
    return sup

r = float(input("Ingrese radio del circulo: "))
s = superficie_circulo(r)

# Redondear con round(numero, decimales)
print("Superficie:", round(s, 2))


# TIP: Es buena practica poner todas las def arriba del archivo 
# y el codigo principal (main) abajo.
