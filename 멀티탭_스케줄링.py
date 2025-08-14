import heapq

capacity,n = map(int,input().split())

num_list = list(map(int,input().split()))

heap = []
in_list = set()

result = 0
heap_size = 0

for i in range(n):
    if heap_size < capacity and not num_list[i] in in_list:
        heapq.heappush(heap,num_list[i])
        in_list.add(num_list[i])
        heap_size += 1
    else:
        if num_list[i] in heap:
            continue
        else:
            heapq.heappop(heap)
            heap_size -= 1
            result += 1
            heapq.heappush(heap,(-1)*num_list[i])
            heap_size += 1
    
print(result)