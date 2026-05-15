print("Programa de matrizes")
m = int(input("Quantas linhas? "))
n = int(input("Quantas colunas? "))

mat = []
for i in range(m):
    mat.append([])
    for j in range(n):
        v = int(input("M[%d][%d]: " %(i+1, j+1)))
        mat[i].append(v)
    
print()
print("Matriz Lida")
for i in range(m):
    print('|', end=" ")
    for j in range(n):
        print("%3d" %mat[i][j], end=" ")
    print('  |')