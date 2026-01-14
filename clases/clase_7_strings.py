# CLASE 7: Manejo de Texto (Strings Avanzado)
# -------------------------------------------
# El texto en Python es muy poderoso. Se comporta parecido a una lista.

print("--- Inicio de la Clase 7 ---")

texto = "Python es Genial"

# 1. Acceso por Indice y Rebanadas (Slicing)
# Igual que las listas, podemos acceder a letras o pedazos.

print("Original:", texto)
print("Primera letra:", texto[0])
print("Ultima letra:", texto[-1])

# Slicing: [inicio : fin : paso]
# El fin no se incluye.

print("Primeras 6 letras:", texto[0:6])  # "Python"
print("Saltando de a 2:", texto[::2])    # "Pto sGna"
print("Invertido:", texto[::-1])         # "laineG se nohtyP" (Truco muy usado)


# 2. Metodos utiles
# Las cadenas tienen herramientas propias.

mail = "   Usuario@Ejemplo.com   "

print("\n--- Limpieza y Formato ---")
print("Original:", mail)

# strip(): saca espacios basura del principio y final
limpio = mail.strip()
print("Sin espacios:", limpio)

# lower() y upper(): minusculas y mayusculas
# Es util para comparar sin importar como escribio el usuario.
print("Minusculas:", limpio.lower())
print("Mayusculas:", limpio.upper())


# 3. Busqueda y Reemplazo

frase = "El gato volador"
nueva_frase = frase.replace("gato", "perro") # Reemplaza texto
print("\nCambio:", nueva_frase)

# 4. Separar texto en Listas (Split) - FUNDAMENTAL
# Sirve para leer archivos CSV o texto separado por comas.

datos = "Juan,Perez,25,Argentina"
lista_datos = datos.split(",") # Corta donde hay una coma

print("\n--- De Texto a Lista (Split) ---")
print("Cadena:", datos)
print("Lista generada:", lista_datos)
print("Nombre:", lista_datos[0])
print("Pais:", lista_datos[3])


# 5. Unir listas en Texto (Join)
# Lo contrario al split.

lista_amigos = ["Ana", "Pedro", "Luis"]
unidos = " - ".join(lista_amigos)
print("\nUnidos:", unidos)
