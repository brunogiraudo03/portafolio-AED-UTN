# CLASE 2: Condicionales y Decisiones
# -----------------------------------
# Aprendemos a que el programa tome caminos distintos usando If.

print("--- Inicio de la Clase 2 ---")

# 1. Estructura If - Else (Si - Sino)
# Sirve para preguntar algo. Si es Verdadero, entra al bloque.

nota = int(input("Ingrese la nota del alumno (1-10): "))

if nota >= 6:
    print("El alumno aprobo la materia.")
    print("Felicidades.")
else:
    print("El alumno no aprobo.")
    print("Debe recuperar.")
    
# Importante: La indentacion (espacio a la izquierda) define que esta adentro del if.

# 2. If - Elif - Else (Multiples opciones)
# A veces no es solo A o B, hay mas casos.

print("--- Categorias ---")
sueldo = float(input("Ingrese sueldo basico: "))

if sueldo < 50000:
    categoria = "Inicial"
    aumento = 1.10 # 10%
elif sueldo < 100000:
    categoria = "Intermedio"
    aumento = 1.05 # 5%
else:
    categoria = "Avanzado"
    aumento = 1.02 # 2%

sueldo_final = sueldo * aumento

print("Categoria asignada:", categoria)
print("Sueldo con ajuste:", sueldo_final)

# 3. Operadores Logicos (and, or, not)
# and: se tienen que cumplir las dos cosas
# or: con que se cumpla una alcanza

edad = 25
tiene_entrada = True

print("--- Control de Acceso ---")
if edad >= 18 and tiene_entrada == True:
    print("Puede pasar al evento")
else:
    print("No puede pasar (o es menor o le falta entrada)")

# Ejercicio para pensar:
# Que pasa si la nota esta fuera de rango (ej: 15 o -1)?
# Se podria agregar un if al principio para validar.

if nota < 1 or nota > 10:
    print("Error: La nota ingresada no es valida")
