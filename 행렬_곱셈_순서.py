import sys
input = sys.stdin.readline

n = int(input())


dis = []
dp = [[sys.maxsize]*(n+1) for _ in range(n+1)]
for i in range(n):
    r,c = map(int,input().split())
    if i == 0:
        dis.append(r)
    dis.append(c)

for i in range(n+1):
    dp[i][i] = 0

def min_mat_mul():
    for size in range(1,n):
        for i in range(1,n - size + 1):
            j = i + size
            for k in range(i,j):
                dp[i][j] = min(dp[i][j],dp[i][k]+dp[k+1][j]+dis[i-1]*dis[k]*dis[j])

            
min_mat_mul()
print(dp[1][n])
