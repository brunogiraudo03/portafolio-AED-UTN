# Trabajo Práctico 1: Gestión de Cabinas de Peaje.
# Algoritmos y Estructuras de Datos. Año 2023
import string

# Inicio del programa
print('"GESTIÓN DE CABINAS DE PEAJE"')

# Variables L(letras) y N(números)
letras = string.ascii_uppercase
numeros = "1", "2", "3", "4", "5", "6", "7 ", "8", "9", "0"

# Carga de patente por teclado
patente = input("Ingrese el número de patente: ").upper()

# País de la patente: condicionales (si la patente es del Mercosur o de otro país)

if len(patente) != 7:
    # Si la patente es diferente de 7 proviene de otro lugar
    print("Otro")
    patente = "Otro"
elif (patente[0] in letras) and (patente[1] in letras) and (patente[2] in numeros) and (patente[3] in numeros) \
        and (patente[4] in numeros) and (patente[5] in letras) and (patente[6] in letras):
    # Si la patente cumple con LLNNNLL es de Argentina
    print(f"La patente: {patente} es de Argentina")
    patente = "Argentina"
elif (patente[0] in letras) and (patente[1] in letras) and (patente[2] in letras) and (patente[3] in numeros) \
        and (patente[4] in letras) and (patente[5] in numeros) and (patente[6] in numeros):
    # Si la patente cumple con LLLNLNN es de Brasil
    print(f"La patente: {patente} es de Brasil")
    patente = "Brasil"
elif (patente[0] in letras) and (patente[1] in letras) and (patente[2] in numeros) and (patente[3] in numeros) \
        and (patente[4] in numeros) and (patente[5] in numeros) and (patente[6] in numeros):
    # Si la patente cumple con LLNNNNN es de Bolivia
    print(f"La patente: {patente} es de Bolivia")
    patente = "Bolivia"
elif (patente[0] in letras) and (patente[1] in letras) and (patente[2] in letras) and (patente[3] in letras) \
        and (patente[4] in numeros) and (patente[5] in numeros) and (patente[6] in numeros):
    # Si la patente cumple con LLLLNNN es de Paraguay
    print(f"La patente: {patente} es de Paraguay")
    patente = "Paraguay"
elif (patente[0] in letras) and (patente[1] in letras) and (patente[2] in letras) and (patente[3] in numeros) \
        and (patente[4] in numeros) and (patente[5] in numeros) and (patente[6] in numeros):
    # Si la patente cumple con LLLNNNN es de Uruguay
    print(f"La patente: {patente} es de Uruguay")
    patente = "Uruguay"
else:
    # Si la patente tiene 7 caracteres pero no cumple con ningún país del mercosur es de otro país
    print("Otro ")
    patente = "Otro"

# Tipo de vehículo

print("Seleccione el tipo de vehículo: \n [0] Motocicleta \n [1] Automóvil \n [2] Camión")
vehiculo = int(input("Escriba aquí: "))

# Método de pago

print("Seleccione el método de pago: \n [1] Manual \n [2] Telepeaje")
f_pago = int(input("Escriba aquí: "))

# País atravesado

print("Seleccione el país donde está la cabina atravesada: ")
print(" [0] Argentina \n [1] Bolivia \n [2] Brasil \n [3] Paraguay \n [4] Uruguay")
pais_atravesado = int(input("Escriba aquí: "))

# Distancia

print("Indique la distancia que recorrió en kilómetros desde la última cabina de peaje que atravesó:")
distancia = float(input("Escriba aquí: "))

# Cálculo de monto por país

if patente == "Argentina":
    monto_a_cobrar = 300
elif patente == "Brasil":
    monto_a_cobrar = 400
elif patente == "Bolivia":
    monto_a_cobrar = 200
elif patente == "Paraguay":
    monto_a_cobrar = 300
elif patente == "Uruguay":
    monto_a_cobrar = 300
else:
    patente = "Otro"
    monto_a_cobrar = 300

pago = monto_a_cobrar

# Cálculo del monto por vehículo

if vehiculo == 0:
    pago = (monto_a_cobrar - (monto_a_cobrar * 50 / 100))
elif vehiculo == 2:
    pago = (monto_a_cobrar * 1.6)
else:
    pago = monto_a_cobrar

# Cálculo del monto por método de pago

if f_pago == 2:
    v_f = (pago - (pago * 0.1))
else:
    v_f = pago

# Resultado de lo que debe pagar
print(f"El valor final del ticket es de: ${v_f}")

# Resultado del valor promedio entre el pago y los kilómetros recorridos

print("El valor promedio pagado por ese vehículo por cada kilómetro recorrido desde la última cabina:")

if distancia != 0:
    valor_promedio = pago / distancia
    v_p_r = round(valor_promedio, 2)
    print(f"${v_p_r}")
else:
    print("No aplica, la cabina actual es la primera que el vehículo atraviesa")
# Fin del programa
