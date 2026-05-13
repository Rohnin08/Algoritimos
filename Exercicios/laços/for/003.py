a = int(input("Valor inicial: "))
b = int(input("Valor final: "))
soma = 0
for i in range(a, b+1):
  if i % 2 == 1:
    soma += i
print("Soma =", soma)