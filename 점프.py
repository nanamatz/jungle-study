n = int(input())

matrix = []*n
possible_matrix = [[0]*n for _ in range(n)]
for _ in range(n):
    matrix.append(list(map(int,input().split())))

if matrix[0][0] != 0 and matrix[0][0] < n:      #초기 설정
    possible_matrix[0][0]= 1

for i in range(n):
    for j in range(n):
        if i == n-1 and j == n-1:
            break
        jump_power = matrix[i][j]
            
        if i + jump_power < n:
            possible_matrix[i+jump_power][j] += possible_matrix[i][j]
        if j + jump_power < n:
            possible_matrix[i][j+jump_power] += possible_matrix[i][j]
        
print(possible_matrix[n-1][n-1])
