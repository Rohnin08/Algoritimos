usuario = ""

senha = ""

tentativas = 0

while tentativas < 10:
    if (usuario != "Igor Bruno") and (senha != "123456"):
        print("#"*17)
        print("Login de usuário")
        print("#"*17)
        usuario = input("\nNome de usuário? ")
        senha = input("\nSenha? ")

    tentativas +1

    if tentativas == 10:
        print("\nTente novamente mais tarde.")