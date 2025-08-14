T = int(input())


for _ in range(T):
    n = int(input())

    coin_list = list(map(int,input().split()))

    amount = int(input())
    dp = [0 for _ in range(amount+1)]
    dp[0] = 1

    for coin in coin_list:
        for am in range(coin,amount+1):
            dp[am] += dp[am-coin]

    print(dp[amount])