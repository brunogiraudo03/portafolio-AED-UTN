# tp simulacro
# cargar 3 nros y decir cual es mayor
a = int(input("a: "))
b = int(input("b: "))
c = int(input("c: "))

if a > b and a > c:
    print("a")
elif b > c:
    print("b")
else:
    print("c")
