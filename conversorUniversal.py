def decimal_para_base(numero, base):
    digitos = "0123456789ABCDEF"
    
    if numero == 0:
        return "0"
    
    resultado = ""
    
    while numero > 0:
        resto = numero % base
        resultado = digitos[resto] + resultado
        numero //= base
        
    return resultado


# Entrada de dados
base1 = int(input("Digite a base do primeiro número (2, 8, 10, 16): "))
num1 = input("Digite o primeiro número: ")

base2 = int(input("Digite a base para converter (2, 8, 10, 16): "))

# Converter para decimal
decimal = int(num1, base1)

# Converter para a nova base
resultado = decimal_para_base(decimal, base2)

print("Resultado:", resultado)