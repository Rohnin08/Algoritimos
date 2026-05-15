mat = [[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]
vet = [-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1,-1]
m = len(mat)
n = len(mat[0])
for i in range(m):
  for j in range(n):
    i = k * n + j
    vet[k] = mat[i][j]