a = float(input("Primeiro lado do triangulo: "))
b = float(input("Segundo lado do triangulo: "))
c = float(input("Terceiro lado do triangulo: "))

if a + b > c and a + c > b and b + c > a:
    if a == b == c:
        print("Hequilatero")
    elif (a == b) or (b == c) or (c == a):
        print("Isósceles")
    elif a != b and a != c and b !=c:
        print("Escaleno")
else:
    print("Não forma triangulo")
    