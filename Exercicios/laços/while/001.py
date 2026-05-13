notas = 0
nota = 0
count = 0

while count < 3:
    nota = int(input("Digite sua nota: "))
    notas += nota
    media = notas/3
    count += 1

print(f"Sua média foi{media:.2f}")