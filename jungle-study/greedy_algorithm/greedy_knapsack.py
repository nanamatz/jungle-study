n,w = map(int,input().split())
item_list = []

for _ in range(n):
    weight,value = map(int,input().split())
    item_list.append((weight,value))

def fraction_knapsack(capacity,items):
    print(items)

    items.sort(key= lambda x : x[1]//x[0],reverse=True)
    
    print(items)

    totalValue = 0

    for item in items:
        if capacity <= 0:
            break
        if item[0] <= capacity:
            capacity -= item[0]
            totalValue += item[1]
        else:
            fraction = float(capacity // item[0])
            totalValue += fraction * item[1]
            capacity = 0
    return totalValue

print(fraction_knapsack(w,item_list))
