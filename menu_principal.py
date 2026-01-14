
import os
import time

def limpiar_pantalla():
    # Detecta si es Windows ('nt') o Linux/Mac ('posix')
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def mostrar_menu():
    print("========================================")
    print("      PORTAFOLIO DE PROYECTOS AED       ")
    print("========================================")
    print("1. Ejecutar Desafio 1 (Segundos a Horas)")
    print("2. Ejecutar Desafio 2 (Secuencias)")
    print("3. Ejecutar Desafio 3 (Notas)")
    print("4. Ver Apuntes de Clases")
    print("5. Salir")
    print("========================================")

def principal():
    opcion = -1
    while opcion != 5:
        limpiar_pantalla()
        mostrar_menu()
        
        try:
            opcion = int(input("Ingrese opcion: "))
            
            if opcion == 1:
                print("\n--- Ejecutando Desafio 1 ---\n")
                # Una forma simple de llamarlo es usando os.system o importando
                # Como son scripts sueltos, os.system es mas seguro para no mezclar variables
                os.system('python "Desafios/desafio de programacion 1 aed.py"')
                input("\nPresione Enter para volver...")
                
            elif opcion == 2:
                print("\n--- Ejecutando Desafio 2 ---\n")
                os.system('python "Desafios/desafio de programacion 2 aed.py"')
                input("\nPresione Enter para volver...")

            elif opcion == 3:
                print("\n--- Ejecutando Desafio 3 ---\n")
                os.system('python "Desafios/desafio de programacion 3 aed.py"')
                input("\nPresione Enter para volver...")
                
            elif opcion == 4:
                print("\nLos apuntes estan en la carpeta 'Clases'.")
                print("Se recomienda leerlos en orden del 1 al 9.")
                input("\nPresione Enter para volver...")

            elif opcion == 5:
                print("Saliendo del sistema...")
                time.sleep(1)
            else:
                print("Opcion incorrecta.")
                time.sleep(1)

        except ValueError:
            print("Error: Debe ingresar un numero.")
            time.sleep(1)
        except Exception as e:
            print("Ocurrio un error:", e)
            input()

if __name__ == '__main__':
    principal()
