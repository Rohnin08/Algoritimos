n = int(input("Digite um número qualquer: "))
fat = 1

while 1 < n:
    fat *= n 
    n -= 1

print(fat)