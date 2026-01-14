texto = input("frase: ")
cont = 0
for letra in texto:
    if letra == 'a' or letra == 'e': # faltan i o u
        cont += 1
print("Vocales encontradas:", cont)
