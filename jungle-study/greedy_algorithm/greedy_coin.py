change = int(input())
coins = list(map(int,input().split()))
coins.sort(reverse=True)
def greedy_coin_change(coins,amount):
    coinCount_list = [0 for _ in range(len(coins))]

    for i in range(len(coins)):
        if amount >= coins[i]:
            coinCount_list[i] = amount//coins[i]
            amount = amount % coins[i]
        
    return coinCount_list

print(greedy_coin_change(coins,change))
        

