# datos

segundos = int(input("inserte los segundos: "))

# proceso

horas = segundos // 3600

h_res = segundos % 3600

minutos = h_res // 60

m_res = h_res % 60

h_res = segundos % 3600

segun = m_res

# resultado

horas_minutos_segundos = str(horas) + ":" + str(minutos) + ":" + str(segun)

if horas <= 24:
    print(horas_minutos_segundos)
else:
    print("Excedido")


# proceso inverso
# datos

h = int(input("ingrese la hora: "))

m = int(input("ingrese la minutos: "))

s = int(input("ingrese la segundos: "))

# procesos

s_h = h * 3600

s_m = m * 60

s_s = s

seg = s_h + s_m + s_s

print("la cantidad de segundos es de:", seg)
