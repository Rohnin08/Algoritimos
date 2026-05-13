nota = float(input("Qual foi sua nota? "))

if nota >= 7:
    print("Aprovado")
elif nota >= 5 < 7:
    print("Recuperação")
    nota_recupercao = float(input("Digite sua nota na recuperação: "))
    if nota_recupercao >= 6:
        print("Aprovado")
    else:
        print("Reprovado")
elif nota < 5:
    print("Reprovado")
