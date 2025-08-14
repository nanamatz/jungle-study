    # 양수, +.-

    equation = input()

    num_list = []
    op_list = []
    digit_5 = ''
    isSubFirst = False
    isAllSame = False

    for ch in equation:
        if ch == '-' or ch == '+':
            op_list.append(ch)
            num_list.append(int(digit_5))
            digit_5 = ''
        else:
            digit_5 += ch
    if digit_5:
        num_list.append(int(digit_5))


    ####뒤로부터 접근해서 연산하는 방법 실패####
    # while(op_list):
    #     result = 0

    #     num2 = num_list.pop()

    #     op = op_list.pop()

    #     num1 = num_list.pop()

    #     if op == '-':
    #         result += num1 - num2
    #     else:
    #         result += num1 + num2
    result_list = []
    sum_list = []
    for i in range(len(num_list)):
        if i == len(num_list) - 1:
            result_list.append(num_list[i])
            sum_list.append(sum(result_list))
            break

        op = op_list[i]

        if op == '-':
            result_list.append(num_list[i])
            sum_list.append(sum(result_list))
            result_list.clear()
            continue
        
        result_list.append(num_list[i])

    num1 = sum_list.pop(0)
    while(sum_list):
        num2 = sum_list.pop(0)
        num1 -= num2

    print(num1)



    #     num_list.append(result)


