lista = [5, 8, 12, 3, 10]
soma = 0

def somar_lista(lista, soma):
    for i in lista:
        soma += i
    return soma

print(somar_lista(lista, soma))