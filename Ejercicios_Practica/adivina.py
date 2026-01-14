import random
secreto = random.randint(1, 100)
intento = -1
intentos = 0

print("Adivina el numero (1-100)")
while intento != secreto:
    intento = int(input("Cual es? "))
    intentos += 1
    if intento > secreto:
        print("Menos")
    elif intento < secreto:
        print("Mas")

print("Ganaste en", intentos, "intentos")
