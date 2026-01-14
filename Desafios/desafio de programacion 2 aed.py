# datos

can = 0
acum = 0
mayores_10 = 0
num_max = -1

# proceso

print("Ingrese numeros (0 para cortar):")
n = int(input("> "))

while n != 0:
    
    can = can + 1
    acum = acum + n
    
    if n > 10:
        mayores_10 = mayores_10 + 1
        
    if num_max == -1 or n > num_max:
        num_max = n
        
    n = int(input("> "))

# calculos finales

if can > 0:
    promedio = acum // can
else:
    promedio = 0

# resultados

print("----------")
print("Cantidad total:", can)
print("Promedio (aprox):", promedio)
print("Mayores a 10:", mayores_10)
print("El maximo fue:", num_max)
