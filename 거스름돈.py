amount = int(input())

coins = [5,2]
coin_count = 0
dp = [float('inf') for _ in range(amount+1)]

dp[0] = 0

for i in range(amount+1):    
    for coin in coins:
        if i < coin:
            continue
        dp[i] = min(dp[i-coin]+1,dp[i])

if dp[amount] == float('inf'):
    print(-1)
else:
    print(dp[amount])
