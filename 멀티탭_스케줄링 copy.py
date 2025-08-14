    capacity,n = map(int,input().split())

    num_list = list(map(int,input().split()))

    multi_tap = []
    result = 0
    for i in range(n):

        if num_list[i] in multi_tap:
            continue

        if len(multi_tap) < capacity:
            multi_tap.append(num_list[i])
            continue
        
        priority_idx = -1
        remove_idx = -1

        for idx, num in enumerate(multi_tap):
            next_use = float('inf')
            for j in range(i+1, n):
                if num_list[j] == num:
                    next_use = j
                    break

            if next_use > priority_idx:
                priority_idx = next_use
                remove_idx = idx

        multi_tap.pop(remove_idx)
        result += 1
        multi_tap.append(num_list[i])

    print(result)
        
        