from random import randint

numeros = []

for i in range(5):
    n = randint(1000, 9999)
    numeros.append(n)

print("Números sorteados: ")

for posicao, numero in enumerate(numeros):
    print(f"{posicao+1}º - {numero}")
    
