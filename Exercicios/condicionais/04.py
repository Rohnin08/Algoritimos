numero1 = int(input("Digite um número: "))
numero2 = int(input("Digite outro número: "))
numero3 = int(input("Digite outro número: "))

if (numero1 > numero2) and (numero1 > numero3): 
    print("O número %d é maior que %d e %d" % (numero1, numero2, numero3))
elif (numero2 > numero1) and (numero2 > numero3): 
    print("O número %d é maior que %d e %d" % (numero2, numero1, numero3))
elif (numero3 > numero1) and (numero3 > numero2): 
    print("O número %d é maior que %d e %d" % (numero3, numero1, numero2))
elif (numero1 == numero2) or (numero1 == numero3) or (numero2 == numero3):
    print(f"Pelo menos dois valores são iguais")