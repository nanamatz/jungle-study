import sys
input = sys.stdin.readline
n = int(input())

num_list = list(map(int,input().split()))

dp = [0 for _ in range(n)]

for i in range(n):
    sub = [dp[k] for k in range(i) if num_list[k] < num_list[i]]
    # result = [num_list[k] for k in range(i) if num_list[k] < num_list[i]]
    # print(result)
    dp[i] = 1 + max(sub,default=0)

print(max(dp))