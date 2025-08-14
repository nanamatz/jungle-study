src = input()
dest = input()

edit_distance = [[(0,'')]*(len(dest)+1)for _ in range(len(src)+1)]
#cmd_list = [['']*(len(dest)+1)for _ in range(len(src)+1)]


for i in range(1,len(src)+1):
    edit_distance[i][0] = (edit_distance[i-1][0][0] + 1,'d')
    #cmd_list[i][0] = 'd'

for j in range(1,len(dest)+1):
    edit_distance[0][j] = (edit_distance[0][j-1][0] + 1,'a')
    #cmd_list[0][j] = 'a'

for i in range(1,len(src)+1):
    for j in range(1,len(dest)+1):
        if src[i-1] == dest[j-1]:
            edit_distance[i][j] = (edit_distance[i-1][j-1][0],'c')
            #cmd_list[i][j] = 'c'
        else:
            choices = [(edit_distance[i-1][j-1][0]+1,'m'), (edit_distance[i-1][j][0]+1,'d'),(edit_distance[i][j-1][0]+1,'a')]
            edit_distance[i][j] = min(choices)

i = len(src)
j = len(dest)
result = []

while i >= 0 and j >= 0:
    if  edit_distance[i][j][1] == 'a':
        j -= 1
        result.append('a')
    elif edit_distance[i][j][1] == 'd':
        i -= 1
        result.append('d')
    elif edit_distance[i][j][1] == 'm':
        i -=1
        j -= 1
        result.append('m')
    else:
        i -= 1
        j -= 1
        result.append('c')

    if i ==0 and j ==0:
        break

result = reversed(result)
i =0

for op in result:
    print(f'{op} {dest[i]}')
    i+=1