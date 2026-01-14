# datos

notas = []

cantidad = int(input("Cuantas notas va a cargar?: "))

# carga

for i in range(cantidad):
    val = int(input("Ingrese nota: "))
    notas.append(val)

# proceso datos

suma = 0
aprobados = 0
baja = 11

for x in notas:
    suma = suma + x
    
    if x >= 6:
        aprobados = aprobados + 1
        
    if x < baja:
        baja = x

# resultados

if cantidad > 0:
    prom = suma / cantidad
else:
    prom = 0

print("Promedio del curso:", prom)
print("Total aprobados:", aprobados)
print("Nota mas baja:", baja)

# busqueda

buscar = int(input("Busque una nota especifica: "))
encontrado = False

for nota in notas:
    if nota == buscar:
        encontrado = True

if encontrado:
    print("La nota esta en la lista")
else:
    print("No se encontro")
