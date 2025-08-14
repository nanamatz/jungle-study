n = int(input())

lec_list = []
rooms = []

class room:
    def __init__(self):
        self.end_time = 0
        self.room_no = 0
        self.size = 0
        self.room_no = 0
    def make_room(self,endtime):
        self.end_time = endtime
        self.size += 1
        self.room_no = self.size

class lecture:
    def __init__(self,index,start,end):
        self.no = index
        self.start_time = start
        self.end_time = end
    def where(self,index):
        self.room_no = index

for _ in range(n):
    index,start,end = map(int,input().split())
    lec_list.append(lecture(index,start,end))


def isEmptyRoom(start_time):
    if not rooms:
        return -1
    for i in range(len(rooms)-1):
        if rooms[i].end_time <= start_time:
            return i
    return -1

lec_list.sort(key=lambda x : x.end_time)

for lec in lec_list:
    start = lec.start_time
    end = lec.end_time
    no = lec.no

    flag = isEmptyRoom(start)
    if flag == -1:
        new_room = room()
        new_room.make_room(end)
        rooms.append(new_room)
    else:
        rooms[flag].end_time = end
        lec.where(flag+1)

print(len(rooms))
