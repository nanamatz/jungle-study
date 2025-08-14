import sys
input = sys.stdin.readline

T = int(input())

for _ in range(T):
    n = int(input())
    interviewees = [None]*(n+1)
    on_the_list = []

    for _ in range(n):
        test,interview = map(int,input().split())
        interviewees[test] = interview

    for test in range(1,n+1):
        interview = interviewees[test]
        isPassed = True
        if on_the_list:
            man = on_the_list[len(on_the_list)-1]
            if man[0] < test and man[1] < interview:    #on_the_list에 있는 모든 합격자와 비교하는 반복문이었으나
                                                    #시간 초과 떠서 제일 마지막 합격자만 비교해서 합격 여부를 바꿨더니 됨.
                isPassed = False
        if isPassed:
            on_the_list.append((test,interview))
    print(len(on_the_list))