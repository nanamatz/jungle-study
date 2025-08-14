import sys
input = sys.stdin.readline

n, amount = map(int,input().split())

coin_list = []
coin_count = 0
for _ in range(n):
    coin = int(input())
    coin_list.append(coin)

for i in range(n-1,-1,-1):
    if amount >= coin_list[i]:
        coin_count += amount // coin_list[i]
        amount = amount % coin_list[i]

print(coin_count)
