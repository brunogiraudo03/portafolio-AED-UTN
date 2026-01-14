# CLASE 8: Diccionarios (Objetos/Mapas)
# ---------------------------------------
# A diferencia de las listas (que usan numeros de indice),
# los diccionarios usan "CLAVES" (nombres) para guardar cosas.
# Son la base de JSON y las Bases de Datos modernas.

print("--- Inicio de la Clase 8 ---")

# 1. Creacion
# Se usan llaves {}
# Estructura: clave : valor

alumno = {
    "nombre": "Bruno",
    "edad": 22,
    "carrera": "Sistemas",
    "promedio": 8.5
}

# 2. Acceso a datos
print("Datos del alumno:")
print("Nombre:", alumno["nombre"])
print("Carrera:", alumno["carrera"])

# 3. Modificar y Agregar
alumno["edad"] = 23 # Cumplio años
alumno["email"] = "bruno@email.com" # Dato nuevo

print("\nDiccionario actualizado:", alumno)


# 4. Cuando usar Listas vs Diccionarios?

# LISTA: Para muchas cosas iguales (ej: temperaturas del mes, nombres de alumnos)
# DICCIONARIO: Para una cosa con muchos detalles (ej: un perfil de usuario)

# Ejemplo Combinado: Lista de Diccionarios (Muy usado)
print("\n--- Base de Datos de Productos ---")

productos = [
    {"id": 1, "nombre": "Laptop", "precio": 1500},
    {"id": 2, "nombre": "Mouse", "precio": 20},
    {"id": 3, "nombre": "Teclado", "precio": 50},
]

for p in productos:
    print(f"Producto: {p['nombre']} - Precio: ${p['precio']}")
    
# Notar la 'f' antes del string, permite meter variables {asi} adentro.
# Se llama f-string y es mas moderno que usar comas.


# 5. Metodos utiles
# keys() -> lista de claves
# values() -> lista de valores

print("\nClaves disponibles:", alumno.keys())
