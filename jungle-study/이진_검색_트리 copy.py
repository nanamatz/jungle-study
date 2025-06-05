from collections import deque
import sys

stack_l = deque()
stack_r = deque()
root = None
#실패작
for line in sys.stdin:
    key = int(line)
    if root == None:
        root = key
        continue
    if stack_l:
        top_l = stack_l[-1]
    else:
        top_l = 1000001
    if stack_r:
        top_r = stack_r[-1]
    else:
        top_r = 1000001
    
    if root > key:
        if top_l > key:
            stack_l.append(key)
        else:
            print(stack_l.pop())
            print(key)
    else:
        while(stack_l):
            print(stack_l.pop())
        if top_r > key:
            stack_r.append(key)
        else:
            print(stack_r.pop())
            print(key)

while(stack_r):
    print(stack_r.pop())

print(root)
