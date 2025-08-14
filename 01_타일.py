n = int(input())

dp = [0]*(n+1)

if n == 0:
    print(0)
elif n == 1:
    print(1)
elif n == 2:
    print(2)
else:
    dp[1] = 1
    dp[2] = 2
    for i in range(3,n+1):
        dp[i] = ((dp[i-1]%15746)+(dp[i-2]%15746))%15746


    print(dp[n])
