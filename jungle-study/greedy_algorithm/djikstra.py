import sys
import heapq

V = int(input())
E = int(input())
src = int(input())

adj_list = [[]for _ in range(V)]

for _ in range(E):
    u,v,w = map(int,input().split())
    adj_list[u].append((v,w))

def djikstra(src,V):
    minheap = []
    dist = [sys.maxsize] * V
    dist[src] = 0
    heapq.heappush(minheap,(dist[src],src))
    
    while(minheap):
        temp = heapq.heappop(minheap)
        u = temp[1]

        for v,w in adj_list[u]:
            if dist[v] > dist[u] + w:
                dist[v] = dist[u] + w
                heapq.heappush(minheap,(dist[v],v))
    return dist


print(djikstra(0,V))