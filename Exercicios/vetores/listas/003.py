import random
lista = []

for i in range(1, 6):
    n = random.randint(100, 999)
    if n % 2 == 0:
        lista.append(n)
print(lista)

    
