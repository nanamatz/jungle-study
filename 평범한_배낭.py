n,amount = map(int,input().split())

dp_bag = [0 for _ in range(amount+1)]

item_list = []

for _ in range(n):
    weight,value = map(int,input().split())
    item_list.append((weight,value))
item_list.sort(reverse=True)

# for capacity in range(1,amount+1):
#     for item in item_list:

#         w = item[0]
#         v = item[1]

#         if w <= capacity:
#             dp_bag[capacity] = max(dp_bag[capacity - w] + v, dp_bag[capacity])
#             break

for w,v in item_list:
    for c in range(amount,w-1,-1):
        dp_bag[c] = max(dp_bag[c],dp_bag[c-w]+v)

print(dp_bag[amount])
