carrinho_de_compras = [] #O programa recebe uma lista vasia

item = " " #Variavel para armazenar os itens

print("MERCADINHO SANTA MARIA - COMPRE E PAGUE") 
print("Instruções: Coloque os itens no carrinho e quando quiser pagar digite 'pagar'.\n ")

while item != "pagar": #Caso o usuário não digite pagar ele vai ficar dentro do laço
    item = input("Adicionar item ao carrinho: ") #Entrada para adicionar o item
    carrinho_de_compras.append(item) #Adiciona o item no final da lista 'carrinho_de_compras'

carrinho_de_compras.pop() #Retira o ultimo item que seria o 'pagar'

print("Seus itens:")
for item in carrinho_de_compras: #Faz um for para listar todos os itens da lista
    print(item)

total = len(carrinho_de_compras) #Conta o numero de itens da lista
print(f"\nTotal de itens: {total}") #Exibe o número da variavel 'total' que é a quantidade de itens da lista


