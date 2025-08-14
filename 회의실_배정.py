import sys
input = sys.stdin.readline

n = int(input())

conf_list = []

for _ in range(n):
    start,end = map(int,input().split())
    conf_list.append((end,start))

conf_list.sort()

conf_time = 0
reserved = []
for conf in conf_list:
    end = conf[0]
    start = conf[1]
    if start >= conf_time:
        conf_time = end
        reserved.append(conf)

print(len(reserved))
    